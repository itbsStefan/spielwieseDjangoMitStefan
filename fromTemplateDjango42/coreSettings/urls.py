"""coreSettings URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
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

from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path, include
from .views import index, view2, view3, begruessung, current_datetime
#from . import views

"""
code zum ordner todos verschoben

#from .views import todoapi, index, view2, current_datetime
from . import views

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
"""


urlpatterns = [

    # Hauptansicht
    path('', index, name='index'),

    #path('', todoapi),
    path('',include('todos.urls')),

    path('hauptanwendung/index.html', index, name='index'),
    path('hauptanwendung/view2.html',view2,name="view2"),
    path('v2',view2,name="view2"),
    path('v3/<str:text>',view3,name="view3"),

    path('hallo', begruessung, name='hallo-seite'),
    path('zeit',current_datetime),

    # Admin Interface
    path('admin/', admin.site.urls),

    # Benutzer
    path('benutzer/', include('benutzer.urls')),

    # TinyMCE
    path('tinymce/', include('tinymce.urls')),

    # django-simple-captcha
    path('captcha/', include('captcha.urls')),
## benötigt  SIMPLE_JWT aus ../baseAPIwebToken/backend/backend/settings.py  
## und 'rest_framework_simplejwt.authentication.JWTAuthentication',
#    path('api/', include('base.api.urls')),

]  + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
