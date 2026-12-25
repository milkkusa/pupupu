from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.client_list, name='client_list'),
    path('client/add/', views.client_create, name='client_create'),
    path('client/<int:pk>/edit/', views.client_edit, name='client_edit'),
    path('client/<int:pk>/delete/', views.client_delete, name='client_delete'),
    path('services/', views.service_list, name='service_list'),
    path('service/add/', views.service_create, name='service_create'),
    path('service/<int:pk>/edit/', views.service_edit, name='service_edit'),
    path('service/<int:pk>/delete/', views.service_delete, name='service_delete'),
    path('register/', views.register, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='agency/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
]