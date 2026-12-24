from django.db import models

class Booking(models.Model):
    room = models.CharField(max_length=20)
    check_in = models.DateField()
    check_out = models.DateField()
    guests = models.PositiveIntegerField()
    name = models.CharField("Full name", max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    total = models.PositiveIntegerField(default=0)
