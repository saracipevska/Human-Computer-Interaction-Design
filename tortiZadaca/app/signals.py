import random

from django.db.models.signals import pre_delete
from django.dispatch import receiver

from .models import *

#koga se brise pekarot, negovite torti po sluc izbor se dodavaat na ostanatite pekari
@receiver(pre_delete, sender=Baker)
def my_handler(sender, instance, **kwargs):
    cakes=Cake.objects.filter(baker=instance)
    other_bakers=Baker.objects.exclude(id=instance.id).all()

    for cake in cakes:
        new_baker=random.choice(other_bakers)
        cake.baker=new_baker
        cake.save()