from django.shortcuts import render
from django.http import HttpRequest, HttpResponse, HttpResponseNotAllowed, JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views import View
from django.core.serializers.json import DjangoJSONEncoder

import uuid

class Product:
    id:str
    slug:str
    name:str
    description:str
    
    def __init__(self, slug, name, description):
        self.id = str(uuid.uuid4())
        self.slug = slug
        self.name = name
        self.description = description
        
    def __str__(self):
        return f"""
    <p>{self.id}</p>
    <p>Name: {self.name}</p>
    <p>Description: {self.description}</p>
    <p>Slug: {self.slug}</p>
    """
class ProductSerializer(DjangoJSONEncoder):
    def get_dict(self, o):
        if isinstance(o, Product):
            print(o.__dict__)
            result = {}
            result["id"] = o.id
            result["slug"] = o.slug
            result["name"] = o.name
            result["description"] = o.description
            return result
        raise TypeError("Serialize error: please use 'Product' class")
    
    def default(self, o):
        if isinstance(o, list):
            result = {"products": []}
            for item in o:
                result["products"].append(self.get_dict(item))
            return result
        elif isinstance(o, Product):
            return self.get_dict(o)
        return super().default(o)

products = [
    Product('first-product', 'First Product', 'Lorem ipsum dolor sit amet consectetur adipisicing elit.'),
    Product('second-product', 'Second Product', 'Lorem ipsum dolor sit amet consectetur adipisicing elit.'),
    Product('third-product', 'Third Product', 'Lorem ipsum dolor sit amet consectetur adipisicing elit.'),
    Product('fourth-product', 'Fourth Product', 'Lorem ipsum dolor sit amet consectetur adipisicing elit.'),
]

class ProductView(View):
    """
    GET -> get(self, request)
    POST -> post(self, request)
    PUT -> put(self, request)
    PATCH - patch(self, request)
    DELETE -> delete(self, request)
    """
    def get(self, request:HttpRequest):
        return JsonResponse(products, safe=False, cls=ProductSerializer)
    def post(self, request:HttpRequest):
        return JsonResponse({"message":"You called POST method"})

def get_product_by_id(request: HttpRequest, id: uuid.UUID):
    """
    Получить продукт по UUID идентификатору
    """
    # Конвертируем UUID в строку для сравнения
    product_id = str(id)
    
    # Ищем продукт с таким ID
    for product in products:
        if product.id == product_id:
            return JsonResponse({
                "id": product.id,
                "slug": product.slug,
                "name": product.name,
                "description": product.description
            })
    
    # Если продукт не найден
    return JsonResponse({
        "error": "Product not found",
        "id": product_id
    }, status=404)
    
        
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


def index(request:HttpRequest):
    return HttpResponse(
        """
        <h1> Main Page</h1>
        """
    )

items = []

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


def json_view(request: HttpRequest):
    return JsonResponse({
        "status_code": 200,
        "reason_phrase": "ok",
        "data": "Hello"
    })


