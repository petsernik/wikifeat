import asyncio
import logging
import os
import subprocess
import sys

from telegram import Message, Update
from telegram.ext import Application, ContextTypes

from bot.handlers.registry import command
from constants import CMD_UPDATE, DIR_PATH, OWNER_ID
from db import reset_user_limit
from i18n import RU_USER_COMMANDS
from script import main as script_main

logger = logging.getLogger(__name__)


@command("admin")
async def admin(update: Update, _: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    message = update.message
    if user is None or user.id != OWNER_ID or message is None:
        return

    await message.reply_text(
        "Админские команды\n"
        "/admin — показать список команд\n"
        "/reborn — сбросить дневной лимит владельца\n"
        "/release — запустить публикацию избранной статьи в каналах бота\n"
        "/pull — обновить код и зависимости, затем перезапустить бота\n"
        "/restart — перезапустить бота\n\n"
        "Пользовательские команды\n"
        "/start — открыть справку бота\n"
        f"{RU_USER_COMMANDS}\n"
        f"/{CMD_UPDATE} — заново загрузить статью из Википедии"
    )


@command("reborn")
async def reborn(update: Update, _: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != OWNER_ID:
        return

    await reset_user_limit(OWNER_ID)

    await update.message.reply_text("Reborn OK")


@command("release")
async def release(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != OWNER_ID:
        return

    await update.message.reply_text("Running release tasks...")

    try:
        await script_main(context.application)
        await update.message.reply_text("Release finished OK")
    except Exception as e:
        await update.message.reply_text(f"Release failed: {e}")


@command("pull", block=False)
async def pull(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    message = update.message
    if user is None or user.id != OWNER_ID or message is None:
        return

    app = context.application
    if app.bot_data.get("pull_in_progress") or app.bot_data.get("restart_requested"):
        await message.reply_text("Обновление или перезапуск уже выполняется.")
        return

    app.bot_data["pull_in_progress"] = True
    try:
        await message.reply_text("Обновляю код и зависимости…")
        for stage, args in (
            ("git pull", ["git", "pull", "--ff-only"]),
            ("pip install", [sys.executable, "-m", "pip", "install", "--no-input", "-r", "requirements.txt"]),
        ):
            try:
                await asyncio.to_thread(
                    subprocess.run,
                    args,
                    cwd=DIR_PATH,
                    env={**os.environ, "GIT_TERMINAL_PROMPT": "0", "GCM_INTERACTIVE": "Never"},
                    stdin=subprocess.DEVNULL,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.STDOUT,
                    encoding="utf-8",
                    errors="replace",
                    creationflags=subprocess.CREATE_NO_WINDOW if os.name == "nt" else 0,
                    timeout=300,
                    check=True,
                )
            except (OSError, subprocess.SubprocessError) as exc:
                logger.exception("Update failed during %s\n%s", stage, getattr(exc, "stdout", ""))
                await message.reply_text(f"Ошибка на этапе {stage}.\n{exc}")
                return

        await _restart_bot(app, message, "Обновление завершено. Перезапускаю бота…")
    finally:
        app.bot_data.pop("pull_in_progress", None)


@command("restart", block=False)
async def restart(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    message = update.message
    if user is None or user.id != OWNER_ID or message is None:
        return

    app = context.application
    if app.bot_data.get("pull_in_progress") or app.bot_data.get("restart_requested"):
        await message.reply_text("Обновление или перезапуск уже выполняется.")
        return

    await _restart_bot(app, message, "Перезапускаю бота…")


async def _restart_bot(app: Application, message: Message, reply: str):
    app.bot_data["restart_requested"] = (message.chat_id, message.message_thread_id or 0)
    try:
        await message.reply_text(reply)
    finally:
        app.stop_running()
