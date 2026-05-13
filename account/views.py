from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import api_view





@api_view(["GET"])
def bienvenue(request):
    return Response("bienvenue sur l'endpoint account")




