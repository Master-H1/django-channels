from django.urls import path
from . import views

urlpatterns = [
    path('lab/', views.lab_dashboard, name='lab_dash'),
    path('lab/update/<int:test_id>/', views.update_lab_test, name='update_lab_test'),
]