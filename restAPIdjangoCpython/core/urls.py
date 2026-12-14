"""
URL configuration for core project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include
from django.conf import settings

from rest_framework.decorators import api_view
from rest_framework.response import Response
@api_view(["GET"])
def index(request):
    return Response(data={
        "message " : "Hallo Welt!",
        "django 6" : "REST API Framework",
        "homepage" : "index",
        "ToDo-URL" : "http://127.0.0.1:8000/todos/",
        "todo-JSON": "/todos/?format=json",
        "API"      : '''todo AnwendungsProgrammierInterface
Dieses ist die REST API erstellt zum lernen der Grundlagen von Django's REST-Framework.

ROUTES TO IMPLEMENT
METHOD  ROUTE       FUNCTIONALITY
GET     /todos/     Läd alle todos als Liste JSON
POST    /todos/     erstellt ein neuen todo todo-Datensatz 
GET     /todo/{id}  liest ein todo Datensatz mit der id
PUT     /todo/{id}/ Aktuallisiert ein todo Datensatz
PATCH   /todo/{id}/ Aktuallisiert Teil eines todo Datensatzes
DELETE  /todo/{id}/ Löscht ein todo Eintrag
''',
    })


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', index),
    path('',include('todos.urls')),
]
