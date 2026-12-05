from django.urls import path
from . import views
urlpatterns = [
    path('', views.home, name='home'),
    path('loginpage/', views.loginpage, name='loginpage'),
    path('login/', views.login, name='login'),
    path('profile/', views.profile, name='profile'),
    path('signup/', views.signup, name='signup'),
    path('history/', views.history, name='history'),

]