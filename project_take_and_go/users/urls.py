from django.urls import path
from . import views


urlpatterns = [
    path('', views.Personal.as_view(), name='lk'),
    path('login/', views.Login.as_view(), name='login'),
    path('logout/', views.logout_user, name='logout'),
    path('registration/', views.Register.as_view(), name='registration'),
    path('change-password/', views.ChangePassword.as_view(), name='password_change'),
    path('reset-password/', views.ResetPassword.as_view(), name='password_reset'),
    path('reset-password/done', views.ResetPasswordDone.as_view(), name='password_reset_done'),
    path('reset-password/<uidb64>/<token>/', views.ResetPasswordConfirm.as_view(), name='password_reset_confirm'),
    path('reset-password/complete/', views.ResetPasswordComplete.as_view(), name='password_reset_complete'),
    path('delete-user', views.DeleteUser.as_view(), name='delete_user')
]