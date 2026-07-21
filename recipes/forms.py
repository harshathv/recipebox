from django import forms
from .models import Recipe


class RecipeForm(forms.ModelForm):
    class Meta:
        model = Recipe
        fields = [
            "title",
            "category",
            "description",
            "ingredients",
            "instructions",
            "prep_time",
            "cook_time",
            "servings",
            "image_url",
        ]
        widgets = {
            "title": forms.TextInput(attrs={"placeholder": "e.g. Lemon Garlic Roast Chicken"}),
            "description": forms.Textarea(attrs={"rows": 2, "placeholder": "A one or two line summary of the dish"}),
            "ingredients": forms.Textarea(attrs={"rows": 8, "placeholder": "1 cup flour\n2 eggs\n1 tsp salt"}),
            "instructions": forms.Textarea(attrs={"rows": 8, "placeholder": "Preheat oven to 200°C\nMix dry ingredients\nBake for 25 minutes"}),
            "prep_time": forms.NumberInput(attrs={"min": 0}),
            "cook_time": forms.NumberInput(attrs={"min": 0}),
            "servings": forms.NumberInput(attrs={"min": 1}),
            "image_url": forms.URLInput(attrs={"placeholder": "https://... (optional)"}),
        }
