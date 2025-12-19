from telegram import Update
from telegram.ext import (Application, CommandHandler, 
                          ContextTypes, MessageHandler,
                          filters)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Hi, I am firts Aminjon's telegram bot")


async def help(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Here is what I can do for you:\n"
        "1. /start - greet you\n"
        "2. /help - show this help message\n"
        "3. Send any other text - I will echo it back to you."
    )


async def messege_handle(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text
    await update.message.reply_text(f"You said this: {user_text}")
