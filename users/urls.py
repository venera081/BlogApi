from django.urls import path
from . import views

urlpatterns = [
    path('registrat/', views.RegistrationAPIVew.as_view()),
    path('authentication/', views.AuthenticationAPIView.as_view())
]