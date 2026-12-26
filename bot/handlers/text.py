import asyncio
import logging

from telegram import Update
from telegram.ext import ContextTypes

from bot.handlers.callbacks import get_user_lang
from bot.services.access import is_spam
from bot.services.article import handle_article
from bot.state.user_state import STATE_GET, STATE_NONE, STATE_RENDERTEXT, STATE_UPDATE, clear_state, get_state
from i18n import translate, TKey
from utils import get_img_buf_by_text

logger = logging.getLogger(__name__)
MAX_RENDERTEXT_LENGTH = 500


async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    uid = update.effective_user.id
    text = (update.message.text or "").strip()

    state = get_state(uid)

    lang_val = await get_user_lang(uid, update.effective_user.language_code)

    if state == STATE_RENDERTEXT:
        if not text:
            await update.message.reply_text(translate(lang_val, TKey.RENDERTEXT_PROMPT))
            return
        if len(text) > MAX_RENDERTEXT_LENGTH:
            await update.message.reply_text(translate(lang_val, TKey.RENDERTEXT_TOO_LONG))
            return
        if is_spam(uid):
            await update.message.reply_text(translate(lang_val, TKey.SPAM_BLOCK))
            return

        try:
            image = await asyncio.to_thread(get_img_buf_by_text, text, require_fit=True)
            if image is None:
                await update.message.reply_text(translate(lang_val, TKey.RENDERTEXT_TOO_LONG))
                return

            with image:
                await update.message.reply_photo(photo=image, filename="rendertext.png")
        except Exception:
            logger.exception("Could not render or send a text image")
            await update.message.reply_text(translate(lang_val, TKey.PROCESSING_ERROR))
        else:
            clear_state(uid)
        return

    if state in (STATE_GET, STATE_NONE, STATE_UPDATE):
        try:
            await handle_article(
                update,
                context,
                text,
                lang_val,
                uid,
                update.effective_chat.id,
                check_limit=True,
                use_cache=state != STATE_UPDATE,
            )
        except:
            await update.message.reply_text(translate(lang_val, TKey.GET_ERROR))
        finally:
            clear_state(uid)
