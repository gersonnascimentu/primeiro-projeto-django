from django import forms
from .models import Carro

class CarroForm(forms.ModelForm):
    class Meta:
        model = Carro
        fields = ['marca', 'modelo', 'ano']
        widgets = {
            'ano': forms.NumberInput(attrs={'min': 1900, 'max': 2100}),
        }

