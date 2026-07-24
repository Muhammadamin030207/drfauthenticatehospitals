from django.urls import path
from .views import (
    HospitalListCreateAPIView,
    HospitalDetailAPIView,
    RegisterAPIView,
    LoginAPIView,
    RefreshAPIView,
    LogoutAPIView,
    ProfileAPIView
)

urlpatterns = [
    path('', HospitalListCreateAPIView.as_view()),
    path('<int:pk>/', HospitalDetailAPIView.as_view()),
    path('register/', RegisterAPIView.as_view()),
    path('login/', LoginAPIView.as_view()),
    path('refresh/', RefreshAPIView.as_view()),
    path('logout/', LogoutAPIView.as_view()),
    path('profile/', ProfileAPIView.as_view()),
]