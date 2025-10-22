from django import forms
from my_app.models import HeartFailureTest

class HeartFailureTestForm(forms.ModelForm):
    class Meta:
        model = HeartFailureTest
        exclude = ['doctor_in_charge', 'created_at', 'status']
