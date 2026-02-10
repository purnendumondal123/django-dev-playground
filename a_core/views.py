from django.http import HttpResponse
from django.conf import settings

def name(request):
    return HttpResponse('My name is purnendu')