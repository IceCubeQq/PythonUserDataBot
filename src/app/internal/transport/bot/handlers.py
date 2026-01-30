from telegram.ext import ContextTypes, CommandHandler, MessageHandler, filters
from app.internal.services.user_service import UserService
from datetime import datetime

class BotHandlers:
    @staticmethod
    async def start(update, context):
        user = update.effective_user
        telegram_id = user.id
        db_user = await UserService.get_or_create_user(telegram_id=telegram_id, user_data={'name': f"{user.name or ''}"})
        welcome_message = (
            f"Привет, {user.name}\n\n"
            f"Я бот для управления вашим профилем\n"
            f"Доступные команды:\n"
            f"/start - Начать работу\n"
            f"/set_phone - Установить номер телефона\n"
            f"/me - Информация о вас\n"
        )
        await update.message.reply_text(welcome_message)

    @staticmethod
    async def set_phone(update, context):
        telegram_id = update.effective_user.id
        db_user = await UserService.get_user_by_id(telegram_id)
        if not db_user:
            await update.message.reply_text("Сначала зарегистрируйтесь с помощью команды /start")
            return
        await update.message.reply_text("Пожалуйста, отправьте ваш номер телефона\n")
        context.user_data['expecting_phone'] = True

    @staticmethod
    async def handle_phone_number(update, context):
        if not context.user_data.get('expecting_phone'):
            return

        telegram_id = update.effective_user.id
        phone_number = update.message.text.strip()
        db_user = await UserService.get_user_by_id(telegram_id)
        if not db_user:
            context.user_data['expecting_phone'] = False
            return
        if not any(c.isdigit() for c in phone_number):
            await update.message.reply_text("Пожалуйста, отправьте корректный номер телефона")
            return

        if len(phone_number) < 10 or len(phone_number) > 15:
            await update.message.reply_text("Неверное количество цифр в номере")
            context.user_data['expecting_phone'] = False
            return

        success = await UserService.set_phone_number(telegram_id, phone_number)
        if success:
            await update.message.reply_text(
                f"Ваш номер телефона сохранен\n\n"
                f"Теперь вам доступны все команды"
            )
        else:
            await update.message.reply_text("Произошла ошибка при сохранении номера телефона")
        context.user_data['expecting_phone'] = False

    @staticmethod
    async def me(update, context):
        telegram_id = update.effective_user.id
        user_info = await UserService.get_user_info(telegram_id)
        if not user_info:
            await update.message.reply_text("Сначала зарегистрируйтесь с помощью команды /start")
            return

        if not user_info['has_phone_number']:
            await update.message.reply_text("Пожалуйста, сначала установите номер телефона с помощью команды /set_phone")
            return
        reg_date = datetime.fromisoformat(user_info['registration_date'].replace('Z', '+00:00'))
        last_activity = datetime.fromisoformat(user_info['last_activity'].replace('Z', '+00:00'))
        message = (
            "Информация о вас:\n\n"
            f"ID: {user_info['telegram_id']}\n"
            f"Имя: {user_info['name']}\n"
            f"Телефон: {user_info['phone_number']}\n"
            f"Дата регистрации: {reg_date.strftime('%d.%m.%Y %H:%M')}\n"
            f"Последняя активность: {last_activity.strftime('%d.%m.%Y %H:%M')}\n\n"
            f"Эндпоинт /me:\nhttp://localhost:8000/api/user/?telegram_id={user_info['telegram_id']}"
        )
        await update.message.reply_text(message)


def get_handlers():
    return [
        CommandHandler("start", BotHandlers.start),
        CommandHandler("set_phone", BotHandlers.set_phone),
        CommandHandler("me", BotHandlers.me),
        MessageHandler(filters.TEXT & ~filters.COMMAND, BotHandlers.handle_phone_number),
    ]