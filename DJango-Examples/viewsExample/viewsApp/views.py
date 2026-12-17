from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpRequest, HttpResponse, HttpResponseNotAllowed, JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views import View
from .models import Task


def index(request:HttpRequest):
    return HttpResponse(
        """
        <h1> Main Page</h1>
        """
    )

items = []

class ProductView(View):
    """
    
    """
    pass

@csrf_exempt
def post_view(request:HttpRequest):
    print("HTTP Method:", request.method)
    content = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Document</title>
</head>
<body>
    <form method="post">
        <input name="item_name" placeholder="Enter item name">
        <button type="submit">Add</button>
    </form>
    <ul>
        """
    for item in items:
        content+=f"<li>{item}</li>"
        
    content+="""
    </ul>
</body>
</html>
        """
    if request.method == 'POST':
        item = request.POST.get("item_name", None)
        if item:
            items.append(item)
        
        return HttpResponse(content)
    elif request.method == 'GET':
        return HttpResponse(content)
    else:
        return HttpResponseNotAllowed(["GET","POST"])

@csrf_exempt    
def request_view(request:HttpRequest):
    """
    GET -> QuerySet -> {"key1": []}
    
    URL-string: 
        key=value &
        %2C -> ','
    
    http://localhost:8000/views/request/?key1=value1%2Cvalue2%2Cvalue3&name=Tom
    
    
    http://localhost:8000/views/request/?key1=value1&key1=value2&key1=value3&name=Tom
    
    """
    
    print("Query-params(GET): ", request.GET)
    print("FormData(POST): ", request.POST)
    print("Port: ",request.get_port())
    print("Host: ",request.get_host())
    
    print("Headers", request.headers)
    print("Cookies", request.COOKIES)
    # print("Body(POST): ", request.body)
    
    # query_param = request.GET.get("key1", None)
    # if query_param:
    #     print("Param:", query_param.split(',')[1])
    response = HttpResponse()
    
    response.headers["MyHeader"]="Hello from Django"
    response.cookies["MyCookie"]= "Hello from django"
    response.status_code = 404
    response.reason_phrase = "Not Found Test"
    response.content = '<h1 style="color: darkred;"> Not Found</h1>'
    return response

def json_view(request:HttpRequest):
    return JsonResponse({
        
        "status": "success",
        "data": {
            "name": "John",
            "age": 30,
            "city": "New York"
        }
    })


# ============================================
# ПРЕДСТАВЛЕНИЯ ДЛЯ УПРАВЛЕНИЯ ЗАДАЧАМИ
# ============================================

def task_list(request: HttpRequest):
    """
    Представление для просмотра всех задач.
    URL: /tasks/
    """
    tasks = Task.objects.all()
    return render(request, 'tasks/task_list.html', {'tasks': tasks})


@csrf_exempt
def task_add(request: HttpRequest):
    """
    Представление для добавления новой задачи.
    URL: /tasks/add/
    Поддерживает GET (отображение формы) и POST (создание задачи)
    """
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        start_date = request.POST.get('start_date')
        end_date = request.POST.get('end_date')
        
        if title and description and start_date and end_date:
            Task.objects.create(
                title=title,
                description=description,
                start_date=start_date,
                end_date=end_date
            )
            return redirect('task_list')
    
    return render(request, 'tasks/task_add.html')


@csrf_exempt
def task_delete(request: HttpRequest, task_id: int):
    """
    Представление для удаления задачи по идентификатору.
    URL: /tasks/delete/<id>/
    """
    task = get_object_or_404(Task, id=task_id)
    
    if request.method == 'POST':
        task.delete()
        return redirect('task_list')
    
    return render(request, 'tasks/task_delete.html', {'task': task})