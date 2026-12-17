from django.shortcuts import render
from django.http import HttpResponse, HttpRequest
from .forms import UserForm

def index(request: HttpRequest):

    return render(request, "formApp_django.html", 
    {"form": UserForm()
    })

def postuser_page(request: HttpRequest):
    if request.method == "POST":
        form = UserForm(request.POST)
        if form.is_valid():
            return HttpResponse("Form is valid")
    else:
        form = UserForm()
    return render(request, "formApp_django.html", {"form": form})
