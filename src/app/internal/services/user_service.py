from typing import Optional, Dict, Any
from django.utils import timezone
from asgiref.sync import sync_to_async
from app.internal.models.telegram_user import TelegramUser


class UserService:
    @staticmethod
    @sync_to_async
    def get_or_create_user(telegram_id, user_data):
        user, created = TelegramUser.objects.get_or_create(telegram_id=telegram_id, defaults={'name': user_data.get('name')})
        return user

    @staticmethod
    @sync_to_async
    def get_user_by_id(telegram_id):
        try:
            return TelegramUser.objects.get(telegram_id=telegram_id)
        except TelegramUser.DoesNotExist:
            return None

    @staticmethod
    @sync_to_async
    def set_phone_number(telegram_id, phone_number_str):
        try:
            user = TelegramUser.objects.get(telegram_id=telegram_id)
            user.phone_number = phone_number_str
            user.last_activity = timezone.now()
            user.save()
            return True
        except TelegramUser.DoesNotExist:
            return False

    @staticmethod
    @sync_to_async
    def get_user_info(telegram_id):
        try:
            user = TelegramUser.objects.get(telegram_id=telegram_id)
            return {
                'telegram_id': user.telegram_id,
                'name': user.name,
                'phone_number': user.phone_number,
                'registration_date': user.registration_date.isoformat(),
                'last_activity': user.last_activity.isoformat(),
                'has_phone_number': bool(user.phone_number),
            }
        except TelegramUser.DoesNotExist:
            return None