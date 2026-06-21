from django import forms
from .models import CoffeeMenu

class CoffeeMenuForm(forms.ModelForm):
    class Meta:
        model = CoffeeMenu
        fields = ['name', 'category', 'price', 'image']