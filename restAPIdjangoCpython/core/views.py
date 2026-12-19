from rest_framework.decorators import api_view, authentication_classes, permission_classes
from rest_framework.response import Response
from rest_framework.authentication import SessionAuthentication, TokenAuthentication
from rest_framework.permissions import IsAuthenticated
from rest_framework import status

from django.shortcuts import get_object_or_404
from django.contrib.auth.models import User
from rest_framework.authtoken.models import Token

from .serializers import UserSerializer


#from rest_framework.decorators import api_view
#from rest_framework.response import Response
@api_view(["QUERY"])
def index(request):
	"""The QUERY method initiates a server-side query. It requests that the target resource process the request content in a safe and idempotent manner, returning the result in the response. It is similar to GET, but allows request content with defined semantics."""
	return Response(data={"nix zu melden hier"})	
@api_view(["HEAD"])
def index(request):
	"""URL ohne Anhang Es ist die HEAD Indexfunktion der Einstiegsseite """
	#return Response( data = {"nix zu melden hier"})	
	return Response(status=status.HTTP_200_OK, data={"nix zu melden hier"})

@api_view(["GET"])
def index(request):
	"""URL ohne Anhang ist die Indexfunktion Dieses ist der GET Aufruf der Einstiegsseite """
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


@api_view(['POST'])
def signup(request):
    '''
    zum eintragen neuer Benutzer in die Datenbank 
    django token wird für die Sitzung erstellt
    todo ich möchte diesen Token ausgeben
    vielleicht besser mit logger  
    '''
#	return Response({})
    serializer = UserSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        user = User.objects.get(username=request.data['username'])
        #print(f"signup {user}", flush=True) # auf der console sehen wer sich registriert hat
        user.set_password(request.data['password'])
        user.save()
        token = Token.objects.create(user=user)
        #print(token, flush=True) # auf der console Anzeige des aktuellen tokens
        return Response({'token': token.key, 'user': serializer.data})
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST) # glaube richtige Import fehlt hier
#    return Response(serializer.errors, status=status.HTTP_200_OK)

@api_view(['POST'])
def login(request):
	"""
	restapiframwork Zeigt ein LoginForm  zum Anmelden als Benutzer
	Ist dieser mit  richtigen Passwort in DB 
	Gibt es ein neuen gültigen Token 
	POST {"username":"benutzer","password":"Password1234"} 
	"""
	#	return Response({})
	#print("login", flush=True)
	user = get_object_or_404(User, username=request.data['username'])
	if not user.check_password(request.data['password']):
		return Response("missing user", status=status.HTTP_404_NOT_FOUND)
	#return Response({"passwort": "OKAY", "requestdata": request.data})
	token, created = Token.objects.get_or_create(user=user)
	#print(created, flush=True) # warscheinlich True wenn kürzlich angemeldet
	#print(token, flush=True)
	serializer = UserSerializer(user)
	return Response({'token': token.key, 'user': serializer.data})

@api_view(['GET'])
@authentication_classes([SessionAuthentication, TokenAuthentication])
@permission_classes([IsAuthenticated])
def test_token(request):
    '''
    http://127.0.0.1:8000/test_token?user=admin&passwort=admin&token=At37C8Al0mkjcnpKJoZfk2SV2xj3eWFieqZqzyIP6WpCTnoWnSQLlAXgYQAPhc1O
    zum Testen ausgegebener Tokens auf der Shell
    in test.rest Token für diesen Request anhängen 
    Antwort vom Server in vscode REST Client plugin 
    kontrollieren
    '''
    return Response("passed for {}".format(request.user.email))
    #return Response({"r": request.data})
