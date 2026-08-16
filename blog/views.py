from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.

def index(request): #request is an object that contains all the information about the request made by the user
    return HttpResponse('Hello, World!') #response is an object that contains all the information about the response that will be sent to the user

