from django.http import JsonResponse, HttpRequest
from django.views.decorators.http import require_GET
from app.internal.models.telegram_user import TelegramUser


@require_GET
def get_user_info(http_request):
    telegram_id = http_request.GET.get('telegram_id')
    if not telegram_id:
        return JsonResponse({'error': 'id телеграмма не найден'}, status=400)

    try:
        user = TelegramUser.objects.get(telegram_id=telegram_id)
        user_info = {
            'telegram_id': int(user.telegram_id),
            'name': user.name,
            'phone_number': user.phone_number,
            'registration_date': user.registration_date.isoformat(),
            'last_activity': user.last_activity.isoformat(),
            'has_phone_number': bool(user.phone_number),
        }
        return JsonResponse({'data': user_info})

    except TelegramUser.DoesNotExist:
        return JsonResponse({'error': 'Пользователь не найден'}, status=404)


