import asyncio
import logging
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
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


# Функция для пересылки сообщений админу
async def forward_to_admin(message: types.Message):
    try:
        # Пересылаем оригинальное сообщение
        await message.forward(ADMIN_ID)
        
        # Дополнительно отправляем информацию о пользователе
        await bot.send_message(
            ADMIN_ID,
            f"👤 Отправитель: @{message.from_user.username or message.from_user.first_name}\n"
            f"🆔 ID: {message.from_user.id}\n"
            f"Имя: {message.from_user.full_name}"
        )
    except Exception as e:
        logging.error(f"Ошибка при пересылке админу: {e}")


# Обработчик команды /start
@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer(
        "Добрый день!\n\nЭто бот-помощник для канала 'Её слово - закон'.\n\nОпишите Ваш запрос"
    )
    
    # Уведомляем админа о новом пользователе
    await bot.send_message(
        ADMIN_ID,
        f"👋 Новый пользователь!\n"
        f"Имя: {message.from_user.full_name}\n"
        f"Username: @{message.from_user.username or 'нет'}\n"
        f"ID: {message.from_user.id}"
    )


# Обработчик всех остальных сообщений (текст, фото, документы и т.д.)
@dp.message()
async def handle_all_messages(message: types.Message):
    # Пересылаем сообщение админу
    await forward_to_admin(message)
    
    # Отвечаем пользователю
    await message.answer(
        "Ваше сообщение принято и будет рассмотрено в рабочее время.\n\n"
        "Если Ваш запрос соответствует нашей тематике, администратор свяжется с Вами."
    )


# Запуск бота
async def main():
    print("Бот запущен...")
    print(f"Ваш ID для ADMIN_ID: {ADMIN_ID}")
    print("Убедитесь, что вы заменили BOT_TOKEN и ADMIN_ID на свои значения!")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
