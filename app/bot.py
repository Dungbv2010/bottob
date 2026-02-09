from telegram.ext import ApplicationBuilder, CommandHandler
from .config import TOKEN
from .db import get_db

async def start(update, context):
    chat_id = update.effective_chat.id
    with get_db() as conn:
        conn.execute(
            "INSERT OR IGNORE INTO users(chat_id) VALUES (?)",
            (chat_id,)
        )
    await update.message.reply_text(
        "👋 Chào bạn\n/on để nhận thông báo\n/off để tắt"
    )

async def on(update, context):
    with get_db() as conn:
        conn.execute(
            "UPDATE users SET is_on=1 WHERE chat_id=?",
            (update.effective_chat.id,)
        )
    await update.message.reply_text("🔔 Đã BẬT")

async def off(update, context):
    with get_db() as conn:
        conn.execute(
            "UPDATE users SET is_on=0 WHERE chat_id=?",
            (update.effective_chat.id,)
        )
    await update.message.reply_text("🔕 Đã TẮT")

def run_bot():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("on", on))
    app.add_handler(CommandHandler("off", off))

    print("🤖 Telegram bot is running...")
    app.run_polling()
