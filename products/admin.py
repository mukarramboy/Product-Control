from django.contrib import admin
from .models import Category, Unit, Supplier, StockEntry

# Register your models here.
admin.site.register(Category)
admin.site.register(Unit)
admin.site.register(Supplier)
admin.site.register(StockEntry)