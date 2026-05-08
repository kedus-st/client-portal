from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('upload_manual/', views.upload_manual, name='upload_manual'),
    path('upload_software/', views.upload_software, name='upload_software'),
    path('upload_data/', views.upload_data, name='upload_data'),
    path('delete_manual/<int:pk>/', views.delete_manual, name='delete_manual'),
    path('delete_software/<int:pk>/', views.delete_software, name='delete_software'),
    path('delete_data/<int:pk>/', views.delete_data, name='delete_data'),
    path('create_organization/', views.create_organization, name='create_organization'),
    path('delete_organization/<int:pk>/', views.delete_organization, name='delete_organization'),
    path('create_user/', views.create_user, name='create_user'),
    path('delete_user/<int:pk>/', views.delete_user, name='delete_user'),
    path('open_ticket/', views.open_ticket, name='open_ticket'),
    path('tickets/<int:pk>/status/', views.update_ticket_status, name='update_ticket_status'),
    path('tickets/<int:pk>/delete/', views.delete_ticket, name='delete_ticket'),
    path('edit_manual/<int:pk>/', views.edit_manual, name='edit_manual'),
    path('edit_software/<int:pk>/', views.edit_software, name='edit_software'),
    path('edit_data/<int:pk>/', views.edit_data, name='edit_data'),
    path('edit_organization/<int:pk>/', views.edit_organization, name='edit_organization'),
    path('edit_user/<int:pk>/', views.edit_user, name='edit_user'),
    path('reset_password/<int:pk>/', views.reset_password, name='reset_password')
]
