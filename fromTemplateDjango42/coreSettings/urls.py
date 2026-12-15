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

#from .views import index
#from .views import index, view2, current_datetime
from .views import *

urlpatterns = [

    # Hauptansicht
    path('', index, name='index'),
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

]  + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
