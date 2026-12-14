from django.shortcuts import get_object_or_404
from django.shortcuts import redirect
from django.shortcuts import render

def index(request):
    """
    Our main index view
    """
    return render(request, 'hauptanwendung/index.html', {'title': 'Anwendung Anwendungsverzeichnis',
    })
    
def stefansicht2(request):
    return render(request, 'hauptanwendung/stefansicht.html', {
    'title': "Anwendung Stefan's Sicht",
    })

def stefansicht(request):    
	return render(request, 'hauptanwendung/stefansicht.html', {'title': 'stefansicht in hauptanwendung',})
