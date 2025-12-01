from django.contrib import admin
from .models import Product, Category, CartItem, Order, UserProfile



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





# class OrderAdmin(admin.ModelAdmin):
#     list_display = ('id','user','total','status','created_at')
#     list_filter = ('status','created_at')
#     readonly_fields = ('items','total','created_at')
# from django.contrib import admin
# from .models import Order
@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'total', 'status', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('user__username', 'id')
    readonly_fields = ('formatted_items',)
    def formatted_items(self, obj):
        import json
        return json.dumps(obj.items, indent=4)
    formatted_items.short_description = "Order Items (JSON Format)"
# admin.site.register(Order, OrderAdmin)

