from django.db import models
from django.urls import reverse


class Recipe(models.Model):
    CATEGORY_CHOICES = [
        ("breakfast", "Breakfast"),
        ("lunch", "Lunch"),
        ("dinner", "Dinner"),
        ("dessert", "Dessert"),
        ("snack", "Snack"),
        ("beverage", "Beverage"),
    ]

    title = models.CharField(max_length=200)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default="dinner")
    description = models.TextField(blank=True, help_text="Short summary of the dish")
    ingredients = models.TextField(help_text="Enter one ingredient per line")
    instructions = models.TextField(help_text="Enter one step per line")
    prep_time = models.PositiveIntegerField(help_text="Prep time in minutes", default=0)
    cook_time = models.PositiveIntegerField(help_text="Cook time in minutes", default=0)
    servings = models.PositiveIntegerField(default=1)
    image_url = models.URLField(blank=True, help_text="Optional link to an image of the dish")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("recipe_detail", kwargs={"pk": self.pk})

    @property
    def total_time(self):
        return self.prep_time + self.cook_time

    @property
    def ingredient_list(self):
        return [line.strip() for line in self.ingredients.splitlines() if line.strip()]

    @property
    def instruction_list(self):
        return [line.strip() for line in self.instructions.splitlines() if line.strip()]
