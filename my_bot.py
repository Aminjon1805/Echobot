from telegram import Update
from dotenv import load_dotenv
import os
from functions import start, help, messege_handle
from telegram.ext import (Application, CommandHandler, 
                          ContextTypes, MessageHandler,
                          filters)

load_dotenv()


TOKEN = os.getenv("token")


def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))

    app.add_handler(CommandHandler("help", help))

    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, messege_handle))

    print("Bot is running ... Press Ctrl + C to stop")


    app.run_polling()


if __name__ == "__main__":
    main()
