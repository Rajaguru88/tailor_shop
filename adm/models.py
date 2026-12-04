

# Create your models here.

from operator import truediv

from django.db import models


class Booking(models.Model):
    customer_name = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=15)

    email = models.EmailField(blank=True)

    dress_type = models.CharField(max_length=100)

    booking_date = models.DateField()

    requirements = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return self.customer_name

class DressDesign(models.Model):
    title = models.CharField(max_length=100, blank=True, null=True)
    image = models.ImageField(upload_to='dress_designs/')

    def __str__(self):
        return self.title