from django.urls import path #, include
from . import views

#from django.conf import settings
#from django.conf.urls.static import static

from rest_framework.decorators import api_view
from rest_framework.response import Response
@api_view(["GET"])
def todoapi(request):
    return Response(data={
        "altindex" : "http://127.0.0.1:8000/hauptanwendung/index.html",
        "message " : "Hallo Welt!",
        "django5.2 " : "REST API Framework",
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

urlpatterns=[
    #path('', todoapi),
    path('td', todoapi),
    path('todos/',views.TodosView.as_view(),name='todos'),
    path('todo/<int:id>/',views.TodoView.as_view(),name='todo')
]