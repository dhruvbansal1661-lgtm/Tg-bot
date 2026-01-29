# Tg-bot
Genie bot
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, CommandHandler, ContextTypes, filters
import os

TOKEN = os.getenv("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Hi 👋\nI am an auto-reply bot.\nSend me anything!"
    )

async def auto_reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.lower()

    if "hi" in text or "hello" in text:
        reply = "Hello 😊 How can I help you?"
    elif "help" in text:
        reply = "Send your question, I’ll reply automatically 🤖"
    elif "bye" in text:
        reply = "Bye 👋 Take care!"
    else:
        reply = "I received your message ✔️"

    await update.message.reply_text(reply)

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, auto_reply))

app.run_webhook(
    listen="0.0.0.0",
    port=int(os.environ.get("PORT", 10000)),
    webhook_url=os.environ.get("WEBHOOK_URL")
)
