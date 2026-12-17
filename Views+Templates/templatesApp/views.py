from django.shortcuts import render
from django.template.response import TemplateResponse

import random
class Person:
    def __init__(self):
        self.name = "Ivan"
        self.surname = "Petrenko"
        self.age = 25
    
    def __str__(self):
        return f"Name: {self.name} Surname: {self.surname} Age: {self.age}"

def text_format(request):
    return TemplateResponse(request, 'text-format.html',{
        "list":[i for i in range(0,10)]
    })

def index(request):
    context = {}
    context["welcome_text"] = "Welcome to Start Page"
    context["html_tag"] = '<h3 style="color: red;"> HTML tag </h3>'
    
    context["value_int"] = 10
    context["value_float"]= 10.5345
    context["value_bool"]= True if random.randint(0,1) == 1 else False
    
    context["week"] = [
        "Monday",
        "Tuesday",
        "Wednesday",
        "Thursday",
        "Friday",
        "Saturday",
        "Sunday",
        1,2
    ]
    
    context["dict"]={"status_code":404, "reason_phrase":"Not Found", "data":None}
    
    context["person"] = Person()
    context["random"] = random.randint(-1, 11)
    context["empty_list"] = []
    return render(request, "index.html", context=context)
