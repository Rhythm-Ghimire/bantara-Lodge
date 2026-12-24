from django.db import models

class Order(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    items = models.TextField()
    total = models.PositiveIntegerField()
    created = models.DateTimeField(auto_now_add=True)