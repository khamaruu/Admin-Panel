from django.urls import path
from . import views

urlpatterns = [
    path('signup/', views.signup_view, name='signup_view'),
    path('login/', views.login, name='login'),
    path('logout/', views.logout, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('superadmin/', views.superadmin, name='superadmin'),
    path('adminlogin/', views.adminlogin, name='adminlogin'),
    path('adminsignup/', views.adminsignup, name='adminsignup'),
    path('edit/<pk>', views.edit, name='edit'),
    path('delete/<pk>', views.delete, name='delete'),
    path('adduser', views.adduser, name='adduser'),
    path('', views.findpath, name='findpath'),

]
