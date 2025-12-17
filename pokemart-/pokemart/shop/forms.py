# shop/forms.py

from django import forms
from .models import Listing, Card ,Category# 👈 Make sure to import your models too

class ListingForm(forms.ModelForm):
    class Meta:
        model = Listing
        fields = ['name','cards', 'price', 'condition']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'cards': forms.SelectMultiple(attrs={'class': 'form-control', 'size': '10'}),
            'price': forms.NumberInput(attrs={'class': 'form-control'}),
            'condition': forms.Select(attrs={'class': 'form-control'}),
        }

# If you also have a CardForm, it would look like this
class CardForm(forms.ModelForm):
    class Meta:
        model = Card
        fields = ['name', 'rarity', 'image_url']
        
class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
        }