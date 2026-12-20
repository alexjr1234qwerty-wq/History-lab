import os
from telegram import (
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    WebAppInfo
)
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes
)

APP_URL = "https://alexjr1234qwerty-wq.github.io/History-lab/"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [[
        InlineKeyboardButton(
            "📚 Открыть HISTORY LAB",
            web_app=WebAppInfo(url=APP_URL)
        )
    ]]

    reply_markup = InlineKeyboardMarkup(keyboard)

    await update.message.reply_text(
        "👋 Добро пожаловать в HISTORY LAB!\n\n"
        "📚 Изучай историю России за 7 класс.\n\n"
        "📖 Подробные пересказы параграфов\n"
        "📝 Ответы на вопросы учебника\n"
        "🎯 Тесты для проверки знаний\n\n"
        "Готов начать? Нажимай кнопку ниже!",
        reply_markup=reply_markup
    )

def main():
    token = os.environ["BOT_TOKEN"]

    app = Application.builder().token(token).build()
    app.add_handler(CommandHandler("start", start))

    app.run_polling()

if __name__ == "__main__":
    main()
