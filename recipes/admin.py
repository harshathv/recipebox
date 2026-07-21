from django.contrib import admin
from .models import Recipe


@admin.register(Recipe)
class RecipeAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "prep_time", "cook_time", "servings", "created_at")
    list_filter = ("category",)
    search_fields = ("title", "description", "ingredients")
