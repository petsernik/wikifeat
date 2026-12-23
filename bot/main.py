import argparse
import asyncio
import contextlib
import logging
import time
from datetime import datetime

import psutil
from telegram.error import TelegramError
from telegram.ext import (
    Application,
    MessageHandler,
    filters,
)

from bot.handlers.registry import get_handlers
from bot.handlers.text import handle_text
from constants import DB_NAME, DB_TEST_NAME, WATCHDOG_SLEEP_TIME, DEAD_TIMEOUT, RESTART_COOLDOWN, BOT_PROCESS_NAME
from db import init_db, close_db, has_featured_articles, update_featured_articles_in_db, update_process_heartbeat, \
    delete_process_heartbeat
from i18n import TRANSLATIONS
from models import LimitedHTTPStuckError, get_app
from parsing.parsers import fetch_featured_titles
from script import start_bot

logger = logging.getLogger(__name__)

_process = psutil.Process()

PID = _process.pid
PID_CREATED = datetime.fromtimestamp(_process.create_time())


async def safe_call(coro, timeout, name):
    try:
        return await asyncio.wait_for(coro, timeout=timeout)
    except Exception:
        logger.exception("watchdog: %s failed", name)
        return None


async def reset_http_layer(app: Application):
    request = app.bot_data["bot_request"]
    polling_request = app.bot_data["polling_request"]

    # мягкий сброс HTTP соединений
    await safe_call(request.shutdown(), 15, "bot_request.shutdown")
    await safe_call(polling_request.shutdown(), 15, "polling_request.shutdown")

    await safe_call(request.initialize(), 15, "bot_request.initialize")
    await safe_call(polling_request.initialize(), 15, "polling_request.initialize")

    # reset metrics
    ts = time.monotonic()
    request.last_success = ts
    polling_request.last_success = ts


async def watchdog(app: Application):
    last_restart = 0.0

    while True:
        await asyncio.sleep(WATCHDOG_SLEEP_TIME)

        now = time.monotonic()

        request = app.bot_data["bot_request"]
        polling_request = app.bot_data["polling_request"]

        bot_dead = now - request.last_success > DEAD_TIMEOUT
        polling_dead = now - polling_request.last_success > DEAD_TIMEOUT

        if not (bot_dead and polling_dead):
            continue

        # 🔒 анти-спам рестартов
        if now - last_restart < RESTART_COOLDOWN:
            continue

        logger.warning("[WATCHDOG] watchdog triggered: bot_dead and polling_dead, resetting HTTP layer")

        try:
            await reset_http_layer(app)

            last_restart = time.monotonic()

            logger.warning("[WATCHDOG] HTTP layer reset successful")

        except Exception:
            logger.exception("[WATCHDOG] HTTP layer reset failed")


async def heartbeat():
    while True:
        try:
            await update_process_heartbeat(
                BOT_PROCESS_NAME,
                PID,
                PID_CREATED,
            )

        except Exception:
            logger.exception("heartbeat failed")

        await asyncio.sleep(20)


def register_handlers(app):
    # регистрируем handlers
    for handler in get_handlers():
        app.add_handler(handler)

    # text router
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text))


class BotApplication(Application):
    async def start(self) -> None:
        await super().start()
        notice = self.bot_data.pop("restart_notice", None)
        if notice is not None:
            self.create_task(self._send_restart_notice(*notice))

    async def _send_restart_notice(self, chat_id: int, thread_id: int) -> None:
        try:
            await self.bot.send_message(
                chat_id=chat_id,
                message_thread_id=thread_id or None,
                text="Бот успешно перезапущен.",
            )
        except (TelegramError, LimitedHTTPStuckError):
            logger.exception("[RESTART] could not send confirmation")


# =========================
# MAIN
# =========================
def main():
    parser = argparse.ArgumentParser(allow_abbrev=False)
    parser.add_argument("--test", action="store_true")
    parser.add_argument("--restart-notice", nargs=2, type=int, metavar=("CHAT_ID", "THREAD_ID"))
    args, extra_args = parser.parse_known_args()
    app = get_app(args.test, application_class=BotApplication)
    if args.restart_notice is not None:
        app.bot_data["restart_notice"] = args.restart_notice

    async def post_init(_: Application):
        logger.info("[INIT] starting application initialization")

        await init_db(DB_TEST_NAME if args.test else DB_NAME)
        logger.info("[INIT] database initialized")

        heartbeat_task = asyncio.create_task(heartbeat())
        app.bot_data["heartbeat_task"] = heartbeat_task
        logger.info("[INIT] heartbeat task started")

        task = asyncio.create_task(watchdog(app))
        app.bot_data["watchdog_task"] = task
        logger.info("[INIT] watchdog task started")

        for lang in TRANSLATIONS.keys():
            try:
                logger.info("[INIT] processing featured articles for lang=%s", lang)

                if await has_featured_articles(lang):
                    logger.info("[INIT] skip lang=%s (already exists)", lang)
                    continue

                titles = await fetch_featured_titles(lang)

                if not titles:
                    logger.warning("[INIT] no titles for lang=%s", lang)
                    continue

                await update_featured_articles_in_db(lang, titles)
                logger.info("[INIT] updated featured articles for lang=%s", lang)

            except Exception as exc:
                logger.exception("[INIT] error lang=%s: %s", lang, exc)

        logger.info("[INIT] completed successfully")

    async def post_shutdown(_: Application):
        logger.info("[SHUTDOWN] starting application shutdown")

        task = app.bot_data.get("heartbeat_task")

        if task:
            logger.info("[SHUTDOWN] cancelling heartbeat task")
            task.cancel()

            with contextlib.suppress(asyncio.CancelledError):
                await task

            # Let the replacement take over the heartbeat while the scheduled check still sees it.
            if not app.bot_data.get("restart_requested"):
                await delete_process_heartbeat(BOT_PROCESS_NAME)

            logger.info("[SHUTDOWN] heartbeat stopped")

        task = app.bot_data.get("watchdog_task")

        if task:
            logger.info("[SHUTDOWN] cancelling watchdog task")
            task.cancel()

            with contextlib.suppress(asyncio.CancelledError):
                await task

            logger.info("[SHUTDOWN] watchdog stopped")

        req = app.bot_data["bot_request"]
        poll = app.bot_data["polling_request"]

        logger.info("[SHUTDOWN] shutting down HTTP layer")

        await req.shutdown()
        await poll.shutdown()

        await close_db()
        logger.info("[SHUTDOWN] database closed")

        logger.info("[SHUTDOWN] completed successfully")

    app.post_init = post_init
    app.post_shutdown = post_shutdown

    register_handlers(app)

    # =========================
    # RUN
    # =========================
    try:
        app.run_polling()
    finally:
        restart_target = app.bot_data.get("restart_requested")
        if restart_target is not None:
            logger.info("[RESTART] starting replacement bot")
            chat_id, thread_id = restart_target
            start_bot(
                *(["--test"] if args.test else []),
                "--restart-notice", str(chat_id), str(thread_id),
                *extra_args,
            )


# =========================
# ENTRYPOINT
# =========================
if __name__ == "__main__":
    logging.basicConfig(
        level=logging.WARNING,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    )
    logger.setLevel(logging.INFO)

    main()
