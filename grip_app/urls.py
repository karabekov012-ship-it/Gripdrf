from django.urls import path
from .views import GripPredict

urlpatterns = [
    path('predict/', GripPredict.as_view(), name='grip_predict')
]