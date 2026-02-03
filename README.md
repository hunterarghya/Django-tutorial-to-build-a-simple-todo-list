# Django App Setup – Quick Guide

This guide walks through creating a Django project, adding an app, configuring URLs, and displaying a simple Hello World page.

## Create Virtual Environment

```bash
python3 -m venv .venv
./.venv/Scripts/activate
```

## Install Django

```bash
pip install django
```

## Create Django Project

```bash
django-admin startproject demo
```

## Create Django App

```bash
cd demo
python manage.py startapp myapp
```

> > creates a new app

## Register App in Project Settings

Go to demo/settings.py and add:

```bash
INSTALLED_APPS = [
...
'myapp',
]
```

> > links the app to the project

## Configure URLs Inside the App

Create a new file inside myapp:
myapp/urls.py

Add:

```bash
from django.urls import path
from . import views

urlpatterns = [
path('', views.home),
]
```

## Create View Function

Open myapp/views.py and add:

```bash
from django.http import HttpResponse

def home(request):
return HttpResponse("Hello World")
```

## Link App URLs to Project URLs

Go to demo/urls.py and update:

```bash
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
path('admin/', admin.site.urls),
path('myapp/', include('myapp.urls')),
]
```

> > typing myapp/ in the address bar forwards routing to myapp.urls

## Run Server

```bash
python manage.py runserver
```

Visit:
http://localhost:8000/myapp/

Output:
Hello World

## Add Templates, Models, and Admin Integration

## Create Homepage Template

Create a templates folder inside the app:
myapp/templates/

Inside it, create:
base.html

## Connect Template Using render()

Open myapp/views.py and use:

```bash
return render(request, 'base.html')
```

This connects the homepage template to a route.

## Create a Model

Open myapp/models.py and define a model with:

- title
- completion status (boolean)

Example fields:
title (text)
completed (true/false)

## Register Model in Admin

Open myapp/admin.py and register the model:

```bash
admin.site.register(<ModelName>)
```

This makes the model visible in the Django admin panel.

## Apply Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

This creates and applies database tables for the model.

## Create Todo Template

Inside myapp/templates/, create:
todo.html (writing html sucks!!)

This file will display the list of todos.

## Render Todos in View

In myapp/views.py:

- Write a function that fetches model objects
- Pass those objects to todo.html using render()

## Connect Todo Route

Open myapp/urls.py and add a route that maps to the todo view.

Example behavior:
Visiting /myapp/todos renders todo.html with data.

## Create Admin User

```bash
python manage.py createsuperuser
```

Username / Email / Password: enter and remember

## Run Server and Use Admin

```bash
python manage.py runserver
```

Open:
http://localhost:8000/admin

Log in using the superuser credentials.
Add or save todo items from the admin panel.

## View Todos

Open:
http://localhost:8000/myapp/todos

All added or updated todos will appear here.
