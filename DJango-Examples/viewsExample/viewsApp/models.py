from django.db import models

# Create your models here.

class Task(models.Model):
    """
    Модель задачи для управления задачами пользователей.
    
    Поля:
    - title: Заголовок задачи (строка, макс. 200 символов)
    - description: Текст задачи (текстовое поле)
    - start_date: Дата начала задачи
    - end_date: Дата завершения задачи
    """
    title = models.CharField(max_length=200, verbose_name='Заголовок')
    description = models.TextField(verbose_name='Описание задачи')
    start_date = models.DateField(verbose_name='Дата начала')
    end_date = models.DateField(verbose_name='Дата завершения')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Создана')
    
    class Meta:
        verbose_name = 'Задача'
        verbose_name_plural = 'Задачи'
        ordering = ['-created_at']
    
    def __str__(self):
        return self.title