from django.urls import path
from .views import *
from .api import *
urlpatterns = [
    path('check-duplicate/', duplicate_check, name='check_duplicate')
]