from django import forms
from .models import HeartFailureTest


class HeartFailureTestForm(forms.ModelForm):
    class Meta:
        model = HeartFailureTest
        exclude = ['doctor_in_charge', 'cholesterol', 'fastingBS', 'heart_disease', 'status']
        
        