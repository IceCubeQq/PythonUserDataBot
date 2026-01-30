from django.db import models
from asgiref.sync import sync_to_async


class TelegramUserManager(models.Manager):
    async def async_get(self, **kwargs):
        return await sync_to_async(self.get)(**kwargs)

    async def async_get_or_create(self, **kwargs):
        return await sync_to_async(self.get_or_create)(**kwargs)


class TelegramUser(models.Model):
    telegram_id = models.IntegerField("ID в Telegram", unique=True)
    name = models.CharField("Имя", max_length=255)
    phone_number = models.CharField("Номер телефона", max_length=12, null=True, blank=True)
    registration_date = models.DateTimeField("Дата регистрации", auto_now_add=True)
    last_activity = models.DateTimeField("Последняя активность", auto_now=True)
    is_active = models.BooleanField("Активен", default=True)
    objects = TelegramUserManager()

    class Meta:
        verbose_name = "Пользователь Telegram"
        verbose_name_plural = "Пользователи Telegram"


