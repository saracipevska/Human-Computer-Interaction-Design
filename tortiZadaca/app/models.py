from tkinter.constants import CASCADE

from django.contrib.auth.models import User
from django.db import models
# Create your models here.

class Baker(models.Model):
    name = models.CharField(max_length=100)
    surname = models.CharField(max_length=100)
    phone = models.IntegerField()
    email = models.EmailField(max_length=100)
    user=models.OneToOneField(User,on_delete=models.CASCADE)

    def __str__(self):
        return self.name + " " + self.surname


class Cake(models.Model):
    # име, цена, тежина, опис слика.
    name=models.CharField(max_length=100)
    price=models.DecimalField(max_digits=20, decimal_places=2)
    weight=models.DecimalField(max_digits=20, decimal_places=2)
    description=models.TextField()
    image=models.ImageField(upload_to="images/", null=True, blank=True)
    baker=models.ForeignKey(Baker, on_delete=models.CASCADE)

    def __str__(self):
        return self.name

