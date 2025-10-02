from django.urls import path
from . import views

urlpatterns = [
    path('profile/', views.UserProfileView.as_view(), name='user-profile'),
    path('me/', views.CurrentUserView.as_view(), name='current-user'),
]