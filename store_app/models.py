from django.db import models
from django.contrib.auth.models import User



# Create your models here.

# class User(models.Model):
#     username = models.CharField(max_length=100, unique=True)
#     password = models.CharField(max_length=100)
#     email = models.EmailField(unique=True)

# class Product(models.Model):
#     name = models.CharField(max_length=100)
#     description = models.TextField(blank=True)
#     price = models.DecimalField(max_digits=10, decimal_places=2)
#     stock = models.IntegerField()    
   

# class Order(models.Model):
#     user= models.ForeignKey(User, on_delete=models.CASCADE) 
#     order_date = models.DateTimeField(auto_now=True)     
    
# class Orderproduct_table(models.Model):
#     order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='order_items')
#     product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='product_orders')
#     quantity = models.PositiveIntegerField()