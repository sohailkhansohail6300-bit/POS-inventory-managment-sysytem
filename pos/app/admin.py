from django.contrib import admin
from .models import Product,CartItem

# Register your models here.
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'selling_price', 'purchase_price', 'stock', 'image','discription')


@admin.register(CartItem)
class CartItemAdmin(admin.ModelAdmin):
    list_display=['user','product_name','quantity','total_price','created_at',]