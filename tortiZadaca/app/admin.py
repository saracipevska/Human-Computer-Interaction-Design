import random

from django.contrib import admin
from django.db.models.aggregates import Count

from app.models import Baker, Cake

# Register your models here.

class CakeAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'weight', 'description', 'image')
    fields = ['name', 'price', 'weight', 'description', 'image', 'baker']
    def save_model(self, request, obj, form, change):
        baker=Baker.objects.filter(user=request.user).first()
        baker_cakes=Cake.objects.filter(baker=baker).all()

        #eden pekar moze da ima max 10 torti vo dadeno vreme
        if not change and baker_cakes.count() >= 10:
            return

        #vk cena na tortite na eden pekar ne smee da nadminuva 10k
        total=0
        for cake in baker_cakes:
            total+=cake.price
        if not change:
            if total+obj.price > 10000:
                return

        #pekar ne moze da dodade torta, ako veke postoi torta so istoto ime
        if Cake.objects.filter(name=obj.name).exists():
            return

        super().save_model(request, obj, form, change)

        #tortite mozat da bidat menuvani samo od pekarite koi gi dodale, a ostanatite pekari moze samo da gi gledaat
    def has_change_permission(self, request, obj = None):
        return obj and obj.baker.user == request.user

class BakerAdmin(admin.ModelAdmin):
    list_display = ('name', 'surname', 'phone', 'email')

    # Пекарите можат да бидат додадени, менувани ибришенисамо од супер - корисници.
    def has_add_permission(self, request):
        return request.user.is_superuser

    def has_change_permission(self, request, obj =None):
        if request.user.is_superuser:
            return True
        return None

    def has_delete_permission(self, request, obj = None):
        return request.user.is_superuser

    # na super korisnicite vo admin panelot im se prikazuvaat pekarite so pomalku od 5 torti
    def get_queryset(self, request):
        qs=super().get_queryset(request)
        if request.user.is_superuser:
            return qs.annotate(cakes_count=Count('cake')).filter(cakes_count__lt=5)
        return qs

admin.site.register(Baker, BakerAdmin)
admin.site.register(Cake, CakeAdmin)