from django.urls import path

from apps.accounts.views import RegisterView, MyLoginView, ConfirmEmailView

app_name = 'accounts'

urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', MyLoginView.as_view(), name='login'),
    path('confirmation/<int:uid>/<str:token>/', ConfirmEmailView.as_view(), name='confirmation'),
    # path('logout/', MyLogoutView.as_view(), name='logout'),
    # path('change/password/', ChangePasswordView.as_view(), name='change-password'),
    # path('profile/', ProfileView.as_view(), name='profile'),
]
