from django.contrib import admin
from .models import Product, Category, CartItem, Order, UserProfile
from .models import Category, Product, CartItem

admin.site.register(Category)
admin.site.register(CartItem)
admin.site.register(UserProfile)



@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    prepopulated_fields = {"slug": ("name",)}

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price', 'stock', 'is_active')
    prepopulated_fields = {"slug": ("name",)}
    list_filter = ('is_active', 'category')

@admin.register(CartItem)
class CartItemAdmin(admin.ModelAdmin):
    list_display = ('product', 'user', 'session_key', 'quantity', 'added_at')
    readonly_fields = ('added_at',)
    # user_app/admin.py




@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id','user','total','status','created_at')
    list_filter = ('status','created_at')
    readonly_fields = ('items','total','created_at')
