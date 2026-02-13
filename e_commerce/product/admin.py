from django.contrib import admin
from .models import Product,Category,Color,Inventory
# Register your models here.
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name','is_available')
    
admin.site.register(Product,ProductAdmin)
admin.site.register(Category)
admin.site.register(Color)
admin.site.register(Inventory)