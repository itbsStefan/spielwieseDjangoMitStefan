from django.shortcuts import get_object_or_404
from django.shortcuts import redirect
from django.shortcuts import render

from django.http import HttpResponse

import datetime

def index(request):
    """
    Our main index view
    """
    return render(request, 'hauptanwendung/index.html', {
        'title': 'Anwendung CoreSettings',
        'newva': 'Text der Indexview <a href="http://127.0.0.1:8000/td">ToDo API</a>',
    })

def view2(request):
    return render(request, 'hauptanwendung/view2.html', {
    #return render(request, 'view2.html', {
        'title': 'Core Anwendung',
        'newva': 'hauptanwendung/view2.html ohne Route',
        'now'  : datetime.datetime.now(),
    })
def view3(request, text):
    return render(request, 'view2.html', {
        'title': 'view2.html Core Anwendung',
        'newva': 'Text der view2+ pfad v3/? ' + text,
        'now'  : datetime.datetime.now(),
    })

def begruessung(request):
    return HttpResponse("Hallo Welt! Willkommen auf meiner Seite.")

def current_datetime(request):
    now = datetime.datetime.now()
    html = '<html lang="de"><body>Es ist jetzt %s.</body></html>' % now
    return HttpResponse(html)