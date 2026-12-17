import uuid
from django.db import models
from datetime import datetime
import random

def rand():
    return random.randint(-100,100)


class Task(models.Model):
    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )
    title = models.CharField(max_length=60)
    description = models.TextField(null=True)
    is_completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    deleted_at = models.DateTimeField(null=True, blank=True)
    integer_field = models.IntegerField(default=rand) 
    
    def __str__(self):
        return f"""
    TaskId: {self.id}
    Title: {self.title}
    IsCompleted: {self.is_completed}
    Created At: {self.created_at}
    Integer: {self.integer_field}
    """
    
    class Meta:
        db_table='dj_tasks'


class Category(models.Model):
    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )
    name = models.CharField(max_length=255)

    #description = models.TextField(null=True)
    #created_at = models.DateTimeField(default=datetime.now())
    #deleted_at = models.DateTimeField(null=True)
    
    def __str__(self):
        return f"CategoryId: {self.id} Name: {self.name}"

    class Meta:
        db_table='dj_categories'

class Product(models.Model):
    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )
    name = models.CharField(null=False, max_length=300)
    description = models.TextField(null=True, blank=True)
    price = models.FloatField(null=False)
    category = models.ForeignKey(Category, null=True, blank=True, default=None, on_delete=models.SET_NULL)
    #created_at = models.DateTimeField(default=datetime.now())
    #deleted_at = models.DateTimeField(null=True)
    
    def __str__(self):
        return f"ProductId: {self.id} Name: {self.name} "  #Price: {self.price} Category: {self.category}
    
    class Meta:
        db_table='dj_products'
        constraints = [
            models.CheckConstraint(
                check=models.Q(price__gt=0),
                name='price_positive'
            )
        ]

