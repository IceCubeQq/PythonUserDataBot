from django.urls import path
from app.internal.transport.rest.handlers import get_user_info


urlpatterns = [
    path('user/', get_user_info),
]