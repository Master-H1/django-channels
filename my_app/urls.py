# your_app/urls.py

from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name="home"),
    path('dashboard/', views.doctor_dashboard, name='doctor_dash'),
    path('notification/read/<int:notification_id>/', views.mark_notification_read, name='mark_notification_read'),
    path('add_test/', views.createTestView, name="add-test"),
    path('logout/', views.logoutView, name="logout"),
]
