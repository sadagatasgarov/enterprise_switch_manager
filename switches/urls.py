from django.urls import path
from . import views

urlpatterns = [
    path('', views.device_list, name='device_list'),
    path('<int:device_id>/interfaces/', views.device_interfaces, name='device_interfaces'),
    path('<int:device_id>/interfaces/<str:interface_name>/configure/', views.configure_interface, name='configure_interface'),
]
