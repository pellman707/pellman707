from pyrogram import Client, filters
from pyrogram.types import ReplyKeyboardMarkup, KeyboardButton
import os

# Данные бота
API_ID = 20636
API_HASH = "c7df6b108d90b0e58f5ce57fc15d34ee"
BOT_TOKEN = "8569537036:AAE6g-hvsOXgTfTm8kV1JSMdomWUzljOnSw"

# Создаем клиент
app = Client("simple_bot", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)


# Обработчик команды /start
@app.on_message(filters.command("start"))
async def start_command(client, message):
    # Создаем клавиатуру с кнопками
    keyboard = ReplyKeyboardMarkup(
        [
            [KeyboardButton("💰 Бюджет до 3 млн"), KeyboardButton("💰 Бюджет до 5 млн")],
            [KeyboardButton("💰 Бюджет до 10 млн"), KeyboardButton("📞 Связаться с Валерой")]
        ],
        resize_keyboard=True
    )

    await message.reply_text(
        "🚗 Привет! Я бот для подбора авто с пробегом.\n\n"
        "Выбери свой бюджет и я подберу лучшие варианты:",
        reply_markup=keyboard
    )


# Обработчик текстовых сообщений
@app.on_message(filters.text & filters.private)
async def handle_text(client, message):
    text = message.text

    if "3 млн" in text:
        await message.reply_text(
            "✅ **Бюджет до 3 млн рублей**\n\n"
            "🚗 **Лучшие варианты:**\n"
            "• Kia Rio (2019-2021) | Седан | Передний\n"
            "• Hyundai Solaris (2018-2020) | Седан | Передний\n"
            "• Volkswagen Polo (2019-2021) | Седан | Передний\n"
            "• Renault Logan (2018-2020) | Седан | Передний\n"
            "• Lada Vesta (2019-2021) | Седан | Передний\n"
            "• Skoda Rapid (2018-2020) | Лифтбек | Передний\n"
            "• Nissan Almera (2018-2020) | Седан | Передний\n"
            "• Chevrolet Cobalt (2019-2021) | Седан | Передний\n\n"
            "💡 *Надежные и экономичные варианты для города*\n\n"
            "📞 **Консультация:** @ValeriyValerich"
        )
    elif "5 млн" in text:
        await message.reply_text(
            "✅ **Бюджет до 5 млн рублей**\n\n"
            "🚙 **Премиум-класс по доступной цене:**\n"
            "• Toyota Camry (2018-2020) | Седан | Передний\n"
            "• Kia Sportage (2019-2021) | Кроссовер | Полный\n"
            "• Skoda Octavia (2019-2021) | Лифтбек | Передний\n"
            "• Hyundai Tucson (2018-2020) | Кроссовер | Полный\n"
            "• Ford Focus (2019-2021) | Хэтчбек | Передний\n"
            "• Mazda CX-5 (2017-2019) | Кроссовер | Полный\n"
            "• Volkswagen Tiguan (2017-2019) | Кроссовер | Полный\n"
            "• Nissan Qashqai (2018-2020) | Кроссовер | Передний\n\n"
            "💎 *Идеальное соотношение комфорта и цены*\n\n"
            "📞 **Консультация:** @ValeriyValerich"
        )
    elif "10 млн" in text:
        await message.reply_text(
            "✅ **Бюджет до 10 млн рублей**\n\n"
            "🏆 **Премиум сегмент:**\n"
            "• BMW 3 Series (2019-2021) | Седан | Задний\n"
            "• Mercedes GLC (2018-2020) | Кроссовер | Полный\n"
            "• Audi A4 (2019-2021) | Седан | Полный\n"
            "• Lexus ES (2018-2020) | Седан | Передний\n"
            "• Volvo XC60 (2018-2020) | Кроссовер | Полный\n"
            "• BMW X3 (2018-2020) | Кроссовер | Полный\n"
            "• Audi Q5 (2017-2019) | Кроссовер | Полный\n"
            "• Mercedes C-Class (2019-2021) | Седан | Задний\n\n"
            "⭐ *Лучшие представители премиум-класса*\n\n"
            "📞 **Консультация:** @ValeriyValerich"
        )
    elif "Связаться" in text or "Валерой" in text:
        await message.reply_text(
            "📞 **Свяжись с Валерой для подбора авто:**\n\n"
            "👤 **Валера** - специалист по автоподбору\n"
            "👉 @ValeriyValerich\n\n"
            "✅ **Поможет с:**\n"
            "• Подбором по вашим критериям\n"
            "• Проверкой истории авто\n"
            "• Технической экспертизой\n"
            "• Сопровождением сделки\n\n"
            "💬 *Напишите прямо сейчас - ответит быстро!*"
        )
    else:
        await message.reply_text(
            "Выбери бюджет из кнопок ниже или напиши /start чтобы начать заново 😊"
        )


# Запуск бота
print("🤖 Бот запускается...")
print("✅ Используется контакт: @ValeriyValerich")
app.run()