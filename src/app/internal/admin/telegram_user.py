from django.contrib import admin
from app.internal.models.telegram_user import TelegramUser


@admin.register(TelegramUser)
class TelegramUserAdmin(admin.ModelAdmin):
    list_display = ('telegram_id', 'name', 'phone_number', 'is_active', 'registration_date')
    list_filter = ('is_active', 'registration_date')
    search_fields = ('telegram_id', 'name', 'phone_number')
    readonly_fields = ('registration_date', 'last_activity')
    fieldsets = (
        ("Идентификаторы", {'fields': ('telegram_id', 'name', 'is_active')}),
        ('Контактная информация', {'fields': ('phone_number',)}),
        ('Даты', {'fields': ('registration_date', 'last_activity')}),
    )