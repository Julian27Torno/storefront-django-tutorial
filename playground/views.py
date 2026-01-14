from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
# pull data from database
# transform
# we can send emails here

def say_hello(request):
    return render(request, 'hello.html', {'name': 'Julian'})