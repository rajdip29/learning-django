# Rajdip Ice Creams

A simple Django website for an ice cream business with pages for Home, About, Services, and Contact.

## Features
- Beautiful landing page with images from Unsplash
- About and Services pages
- Contact form that saves submissions to the database
- Success message after form submission

## Requirements
- Python 3
- Django

## Run locally
1. Open the project folder
2. Install dependencies if needed:
   ```bash
   pip install django
   ```
3. Run migrations:
   ```bash
   python manage.py migrate
   ```
4. Start the development server:
   ```bash
   python manage.py runserver
   ```
5. Open http://127.0.0.1:8000/

## Tests
Run:
```bash
python manage.py test
```
