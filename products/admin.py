from django.contrib import admin

from django.contrib import admin
from .models import Customer, Product, Order

class OrderAdmin(admin.ModelAdmin):
    list_display = ("customer", "product", "quantity")
    list_filter = ("customer", "product")   # filter qo‘shish
    search_fields = ("customer__name", "product__name")

admin.site.register(Customer)
admin.site.register(Product)
admin.site.register(Order, OrderAdmin)


# Register your models here.
