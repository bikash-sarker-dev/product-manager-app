from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.user_login, name="login"),
    path('register/', views.user_register, name="register"),
    path('logout/', views.user_logout, name="logout"),
    path('password-reset/', views.password_reset_request, name="password_reset"),
    path('password-reset-confirm/<uidb64>/<token>/', views.password_reset_confirm, name="password_reset_confirm"),
    path('password-reset-done/', views.password_reset_done, name="password_reset_done"),
    path('password-reset-complate/', views.password_reset_complate, name="password_reset_complate"),

    path('', views.home, name="home"),
    path('expenses/', views.expense_list, name="expense_list"),
    
    path('expenses/create/', views.expense_create, name="expense_create"),

    path('expenses/update/<int:expense_id>', views.expense_update, name="expense_update"),
    path('expenses/delete/<int:expense_id>', views.expense_delete, name="expense_delete"),
 
]
