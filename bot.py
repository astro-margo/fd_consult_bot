import asyncio
import logging
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from aiogram.enums.parse_mode import ParseMode

# Настройка логирования
logging.basicConfig(level=logging.INFO)

# Токен вашего бота (получите у @BotFather)
BOT_TOKEN = "8774429152:AAE7c1xC_OT-nh_s5g7qxVmPWNZPcFOEh4A"

# Ваш ID в Telegram (получите у @userinfobot)
ADMIN_ID = 675302197  # Замените на ваш ID

# Инициализация бота и диспетчера
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# Создание клавиатуры с кнопкой "Консультация"
def get_consultation_keyboard():
    button = KeyboardButton(text="Консультация")
    keyboard = ReplyKeyboardMarkup(
        keyboard=[[button]],
        resize_keyboard=True,
        one_time_keyboard=False
    )
    return keyboard

# Функция для пересылки сообщений админу
async def forward_to_admin(message: types.Message, text: str = None):
    try:
        if text:
            # Если передали текст, отправляем его
            await bot.send_message(
                ADMIN_ID,
                f"📨 Сообщение от @{message.from_user.username or message.from_user.first_name} (ID: {message.from_user.id}):\n\n{text}"
            )
        else:
            # Иначе пересылаем оригинальное сообщение
            await message.forward(ADMIN_ID)
            # Дополнительно отправляем информацию о пользователе
            await bot.send_message(
                ADMIN_ID,
                f"👤 Отправитель: @{message.from_user.username or message.from_user.first_name}\n🆔 ID: {message.from_user.id}"
            )
    except Exception as e:
        print(f"Ошибка при пересылке админу: {e}")

# Обработчик команды /start
@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    # Приветственное сообщение
    await message.answer(
        "Здравствуйте, чем могу помочь?",
        reply_markup=get_consultation_keyboard()
    )
    
    # Уведомляем админа о новом пользователе
    await bot.send_message(
        ADMIN_ID,
        f"👋 Новый пользователь!\n"
        f"Имя: {message.from_user.full_name}\n"
        f"Username: @{message.from_user.username or 'нет'}\n"
        f"ID: {message.from_user.id}"
    )

# Обработчик нажатия на кнопку "Консультация"
@dp.message(lambda message: message.text == "Консультация")
async def handle_consultation(message: types.Message):
    # Ответ пользователю
    await message.answer(
        "Спасибо за запрос, администратор скоро свяжется с вами",
        reply_markup=get_consultation_keyboard()
    )
    
    # Уведомляем админа о запросе консультации
    await bot.send_message(
        ADMIN_ID,
        f"📞 ЗАПРОС КОНСУЛЬТАЦИИ!\n"
        f"От: @{message.from_user.username or message.from_user.first_name} (ID: {message.from_user.id})\n"
        f"Время: {message.date}"
    )

# Обработчик всех текстовых сообщений (кроме команды /start и кнопки)
@dp.message()
async def handle_all_messages(message: types.Message):
    # Пересылаем сообщение админу
    await forward_to_admin(message)
    
    # Опционально: отвечаем пользователю, что сообщение получено
    await message.answer("Сообщение получено, администратор ответит в ближайшее время")

# Обработчик фото
@dp.message(lambda message: message.photo)
async def handle_photo(message: types.Message):
    # Пересылаем фото админу
    await forward_to_admin(message)
    await message.answer("📸 Фото получено, администратор увидит его")

# Обработчик документов
@dp.message(lambda message: message.document)
async def handle_document(message: types.Message):
    # Пересылаем документ админу
    await forward_to_admin(message)
    await message.answer("📄 Документ получен, администратор ознакомится")

# Запуск бота
async def main():
    print(f"Бот запущен...")
    print(f"Ваш ID для ADMIN_ID: {ADMIN_ID}")
    print("Убедитесь, что вы заменили ADMIN_ID на свой ID в коде!")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())