from django.shortcuts import render

# Create your views here.

from django.http import HttpResponse


def index(request):
    #return HttpResponse("Quizfragen index Seite.")
    return render(request, 'quizfragen/index.html', {
    'title': 'Fragen & Antworten',
    'frage': "Wie ist das Wetter Heute?",
    'antwort':"Es ist schön, im Osten geht die Sonne auf ;-)",    
    })

def stef(request):    
	return render(request, 'quizfragen/stef.html', {
	'title': ' in def stef titel=Quiz Fragen',
	'überschrift': 'Quiz Fragen aus 1000 und einer Nacht',
	})

