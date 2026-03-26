from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# ←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←
TOKEN = "8774429152:AAE7c1xC_OT-nh_s5g7qxVmPWNZPcFOEh4A"          # ← Замените
ADMIN_ID = 675302197                           # ← Замените на ваш ID
# ←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Привет! Напишите ваш запрос, и администратор скоро свяжется с вами.")

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    message_text = update.message.text

    # Автоответ пользователю
    await update.message.reply_text("Спасибо за запрос, администратор скоро свяжется с вами.")

    # Пересылка сообщения администратору
    forward_text = f"Новое сообщение от @{user.username or 'без username'} (ID: {user.id}):\n\n{message_text}"
    await context.bot.send_message(chat_id=ADMIN_ID, text=forward_text)

def main():
    application = Application.builder().token(TOKEN).build()

    # Команда /start
    application.add_handler(CommandHandler("start", start))

    # Все текстовые сообщения (кроме команд)
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    print("Бот запущен...")
    application.run_polling()

if __name__ == "__main__":
    main()