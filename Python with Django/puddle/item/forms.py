from unicodedata import category
from django import forms

from .models import Item

INPUT_CLASS = "w-full px-6 py-4 rounded-xl border"


class NewItemForm(forms.ModelForm):
    class Meta:
        model = Item
        fields = {"category", "name", "description", "price", "item_image"}
        widgets = {
            "category": forms.Select(
                attrs={
                    "class": INPUT_CLASS,
                }
            ),
            "name": forms.TextInput(
                attrs={
                    "class": INPUT_CLASS,
                }
            ),
            "description": forms.Textarea(
                attrs={
                    "class": INPUT_CLASS,
                }
            ),
            "price": forms.NumberInput(
                attrs={
                    "class": INPUT_CLASS,
                }
            ),
            "item_image": forms.FileInput(
                attrs={"class": INPUT_CLASS, "accept": ".png,.jpg,.jpeg"}
            ),
        }


class EditItemForm(forms.ModelForm):
    class Meta:
        model = Item
        fields = {"name", "description", "price", "item_image", "is_sold"}
        widgets = {
            "name": forms.TextInput(
                attrs={
                    "class": INPUT_CLASS,
                }
            ),
            "description": forms.Textarea(
                attrs={
                    "class": INPUT_CLASS,
                }
            ),
            "price": forms.NumberInput(
                attrs={
                    "class": INPUT_CLASS,
                }
            ),
            "item_image": forms.FileInput(
                attrs={"class": INPUT_CLASS, "accept": ".png,.jpg,.jpeg"}
            ),
        }
