# RecipeBox — Recipe Management System

A minimalist, full-stack recipe management web app built with Python and Django.
Supports complete CRUD (Create, Read, Update, Delete) operations for recipes,
backed by SQLite, with a clean, responsive HTML/CSS interface.

## Features

- **Browse** all recipes in a responsive card grid
- **Search & filter** by title, ingredient, or category
- **View** full recipe details (ingredients, step-by-step instructions, timing, servings)
- **Add** new recipes through a simple form
- **Edit** existing recipes
- **Delete** recipes with a confirmation step
- Minimalist design system: neutral palette, single accent color, generous whitespace
- Fully responsive layout (mobile, tablet, desktop)
- Django admin panel for quick data management

## Tech Stack

- **Backend:** Python, Django (models, class-based views, URL routing, forms)
- **Database:** SQLite (default, zero configuration)
- **Frontend:** Django templates, HTML5, CSS3 (no external CSS/JS frameworks)

## Project Structure

```
recipe_manager/
├── manage.py
├── requirements.txt
├── recipe_manager/          # Project settings, root URLs
│   ├── settings.py
│   └── urls.py
└── recipes/                 # Recipe app
    ├── models.py            # Recipe model
    ├── forms.py             # RecipeForm (create/update)
    ├── views.py              # CRUD views (List, Detail, Create, Update, Delete)
    ├── urls.py               # App URL routes
    ├── admin.py              # Django admin registration
    ├── management/commands/seed_recipes.py  # Sample data seeder
    ├── templates/recipes/    # HTML templates
    └── static/recipes/css/style.css  # Minimalist stylesheet
```

## Getting Started

1. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Apply migrations**
   ```bash
   python manage.py migrate
   ```

3. **(Optional) Seed sample recipes**
   ```bash
   python manage.py seed_recipes
   ```

4. **(Optional) Create an admin user**
   ```bash
   python manage.py createsuperuser
   ```

5. **Run the development server**
   ```bash
   python manage.py runserver
   ```

6. Open your browser to **http://127.0.0.1:8000/**
   - Admin panel: **http://127.0.0.1:8000/admin/**

## Routes

| URL                          | View               | Description                  |
|------------------------------|---------------------|-------------------------------|
| `/`                          | RecipeListView      | Browse & search all recipes  |
| `/recipe/<id>/`              | RecipeDetailView    | View a single recipe         |
| `/recipe/new/`               | RecipeCreateView    | Add a new recipe             |
| `/recipe/<id>/edit/`         | RecipeUpdateView    | Edit an existing recipe      |
| `/recipe/<id>/delete/`       | RecipeDeleteView    | Confirm & delete a recipe    |

## Notes

- `DEBUG = True` and the bundled `SECRET_KEY` are fine for local development only.
  For any production deployment, set `DEBUG = False`, move the secret key to an
  environment variable, and configure `ALLOWED_HOSTS`.
- The database file `db.sqlite3` is created automatically the first time you run
  `migrate`.
