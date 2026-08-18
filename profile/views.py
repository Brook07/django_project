from django.http import HttpResponse

def home(request):
    return HttpResponse("Hello from Blog 1!")

def landingpage(request):
    return HttpResponse("Welcome to the landing page of Blog 1!")