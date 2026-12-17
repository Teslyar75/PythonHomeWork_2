from django.shortcuts import render
from datetime import datetime
from .models import Task

def seed():
    Task.objects.create(
        title="task1",
        description="Lorem Ipsum is simply dummy text of the printing and typesetting industry. Lorem Ipsum has been the industry's standard dummy text ever since the 1500s, when an unknown printer took a galley",
        is_completed=False
    ).save()
    Task.objects.create(
        title="task2",
        description="Lorem Ipsum is simply dummy text of the printing and typesetting industry. Lorem Ipsum has been the industry's standard dummy text ever since the 1500s, when an unknown printer took a galley",
        is_completed=True
    ).save()
    Task.objects.create(
        title="task3",
        description="Lorem Ipsum is simply dummy text of the printing and typesetting industry. Lorem Ipsum has been the industry's standard dummy text ever since the 1500s, when an unknown printer took a galley",
        is_completed=False
    ).save()
    Task.objects.create(
        title="task4",
        description="Lorem Ipsum is simply dummy text of the printing and typesetting industry. Lorem Ipsum has been the industry's standard dummy text ever since the 1500s, when an unknown printer took a galley",
        is_completed=True
    ).save()
    Task.objects.create(
        title="task5",
        description="Lorem Ipsum is simply dummy text of the printing and typesetting industry. Lorem Ipsum has been the industry's standard dummy text ever since the 1500s, when an unknown printer took a galley",
        is_completed=False
    ).save()
    Task.objects.create(
        title="task6",
        description="Lorem Ipsum is simply dummy text of the printing and typesetting industry. Lorem Ipsum has been the industry's standard dummy text ever since the 1500s, when an unknown printer took a galley",
        is_completed=True
    ).save()
    Task.objects.create(
        title="task7",
        description="Lorem Ipsum is simply dummy text of the printing and typesetting industry. Lorem Ipsum has been the industry's standard dummy text ever since the 1500s, when an unknown printer took a galley",
        is_completed=True,
        deleted_at=datetime.now()
    ).save()
    Task.objects.create(
        title="task8",
        description="Lorem Ipsum is simply dummy text of the printing and typesetting industry. Lorem Ipsum has been the industry's standard dummy text ever since the 1500s, when an unknown printer took a galley",
        is_completed=True,
        deleted_at=datetime.now()
    ).save()
    
    
# seed()


def print_tasks(tasks):
    print("-"*30)
    for task in tasks:
        print(task)
    print("-"*30)

tasks = Task.objects.all().order_by("-title")

for task in tasks:
    print(task)

print("FILTER:")
    
filter_tasks = Task.objects.filter(deleted_at=None).order_by("title")
print_tasks(filter_tasks)


filter_tasks = Task.objects.filter(is_completed=True).order_by("title")
print_tasks(filter_tasks)


# OR|

filter_tasks = Task.objects.filter(deleted_at=None) | Task.objects.filter(is_completed=True)

filter_tasks = filter_tasks.order_by("title")
print_tasks(filter_tasks) 

# AND &

filter_tasks = Task.objects.filter(deleted_at=None) & Task.objects.filter(is_completed=True)

filter_tasks = filter_tasks.order_by("title")
print_tasks(filter_tasks) 


# gt, gte, lt, lte

filter_tasks = Task.objects.filter(integer_field__lte=0).order_by("title")
print_tasks(filter_tasks)

filter_tasks = Task.objects.filter(integer_field__in=[-51,-8,81]).order_by("title")
print_tasks(filter_tasks)

filter_tasks = Task.objects.filter(integer_field__range=(-50, 9)).order_by("title")
print_tasks(filter_tasks)

# <field_name>__contians
# contains, icontains
# startswith, istartswith
# endswith, iendswith

filter_tasks = Task.objects.exclude(integer_field__lt=0)
print_tasks(filter_tasks)

from django.core.exceptions import ObjectDoesNotExist

task = Task.objects.get(id='1860ad222c7542938209a0aa546080d1')
print(task)

try:
    task = Task.objects.get(id='1860ad222c7542938209a0aa546080d2')
    print(task)
except ObjectDoesNotExist:
    print("Not Found")
    
# task = Task.objects.get_or_create(id='3ff2537f4ddb46028a6b7181f20e6dd7',
#                                   title="NEW Task",description="dde")

print(Task.objects.order_by("title").first())
print(Task.objects.order_by("title").last())

task = Task.objects.get(id='43646d4035e04bbaa944754a04404230')

print(task)

task.title="New"

task.save()

