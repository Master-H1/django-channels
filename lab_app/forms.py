from django import forms
from my_app.models import HeartFailureTest

class HeartFailureTestLabForm(forms.ModelForm):
    class Meta:
        model = HeartFailureTest
        fields = ['cholesterol','fastingBS']
