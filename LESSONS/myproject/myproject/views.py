#from django.http import HttpResponse
from django.shortcuts import render

def homepage(request):
    #return HttpResponse("Welcome to the Homepage!")
    return render(request, 'Home.html')

def about(request):
    #return HttpResponse("This is the About page.")
    return render(request, 'about.html')