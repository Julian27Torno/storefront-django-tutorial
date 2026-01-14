from django.urls import path 
from . import views


#url conf module - basically means this is the url configuration
urlpatterns = [
    path('hello/', views.say_hello)
]