from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

# this is where you write your system loggic functionalities

def home(request):
    return render(request, 'index.html')

def course(request):
    courses = [  
        {'name': 'Python Programming'},
        {'name': 'Web Development'},
        {'name': 'Data Science'},
    ]
    return render(request, 'course.html', {'courses': courses})

def players(request):
    players = [  
        {'name': 'John', 'position': 'Forward'},
        {'name': 'Smith', 'position': 'Midfielder'},
        {'name': 'Bob', 'position': 'Defender'},
    ]
    return render(request, 'players.html', {'players': players})