from django.core.management.base import BaseCommand
from recipes.models import Recipe


SAMPLE_RECIPES = [
    {
        "title": "Lemon Garlic Roast Chicken",
        "category": "dinner",
        "description": "A simple weeknight roast chicken with bright lemon and garlic flavor.",
        "ingredients": "1 whole chicken\n2 lemons\n6 garlic cloves\n2 tbsp olive oil\n1 tsp salt\n1 tsp black pepper\nFresh thyme",
        "instructions": "Preheat oven to 200°C\nPat chicken dry and rub with olive oil\nStuff cavity with lemon halves, garlic, and thyme\nSeason skin generously with salt and pepper\nRoast for 75-90 minutes until juices run clear\nRest for 10 minutes before carving",
        "prep_time": 15,
        "cook_time": 90,
        "servings": 4,
    },
    {
        "title": "Classic Overnight Oats",
        "category": "breakfast",
        "description": "A make-ahead breakfast that's creamy, fast, and endlessly customizable.",
        "ingredients": "1/2 cup rolled oats\n1/2 cup milk\n1/4 cup yogurt\n1 tbsp chia seeds\n1 tbsp honey\nFresh berries",
        "instructions": "Combine oats, milk, yogurt, chia seeds, and honey in a jar\nStir well and cover\nRefrigerate overnight\nTop with fresh berries before serving",
        "prep_time": 5,
        "cook_time": 0,
        "servings": 1,
    },
    {
        "title": "Spaghetti Aglio e Olio",
        "category": "dinner",
        "description": "A five-ingredient Italian classic built on garlic, olive oil, and chili flakes.",
        "ingredients": "400g spaghetti\n6 garlic cloves, sliced\n1/2 cup olive oil\n1 tsp chili flakes\nFresh parsley\nSalt to taste\nParmesan for serving",
        "instructions": "Cook spaghetti in salted water until al dente\nWarm olive oil and gently fry garlic until golden\nAdd chili flakes and a splash of pasta water\nToss in drained spaghetti and parsley\nServe immediately with parmesan",
        "prep_time": 10,
        "cook_time": 15,
        "servings": 3,
    },
    {
        "title": "Dark Chocolate Chip Cookies",
        "category": "dessert",
        "description": "Chewy in the middle, crisp at the edges, loaded with dark chocolate.",
        "ingredients": "2 1/4 cups flour\n1 tsp baking soda\n1 tsp salt\n1 cup butter, softened\n3/4 cup sugar\n3/4 cup brown sugar\n2 large eggs\n2 cups dark chocolate chips",
        "instructions": "Preheat oven to 190°C\nWhisk flour, baking soda, and salt\nCream butter with both sugars until fluffy\nBeat in eggs one at a time\nFold in dry ingredients and chocolate chips\nScoop onto trays and bake for 9-11 minutes",
        "prep_time": 20,
        "cook_time": 11,
        "servings": 24,
    },
    {
        "title": "Iced Matcha Latte",
        "category": "beverage",
        "description": "A café-style matcha latte you can whisk together in five minutes.",
        "ingredients": "2 tsp matcha powder\n2 tbsp hot water\n1 cup milk\n1 tbsp honey or simple syrup\nIce",
        "instructions": "Sift matcha powder into a bowl to remove clumps\nWhisk in hot water until smooth and frothy\nFill a glass with ice\nPour in milk and sweetener\nTop with the whisked matcha",
        "prep_time": 5,
        "cook_time": 0,
        "servings": 1,
    },
]


class Command(BaseCommand):
    help = "Seed the database with a handful of sample recipes"

    def handle(self, *args, **options):
        created_count = 0
        for data in SAMPLE_RECIPES:
            _, created = Recipe.objects.get_or_create(title=data["title"], defaults=data)
            if created:
                created_count += 1
        self.stdout.write(self.style.SUCCESS(f"Seeded {created_count} new recipe(s)."))
