from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Product(models.Model):
    relation=models.ForeignKey(User, on_delete=models.CASCADE)
    name=models.CharField(max_length=30,null=False)
    category=models.CharField(max_length=50,null=False)
    selling_price=models.FloatField(null=False)
    purchase_price=models.FloatField(null=False)
    discription=models.TextField(null=False)
    stock=models.IntegerField(null=False)
    image=models.ImageField(upload_to='media/images/',null=False)

class CartItem(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    product_name = models.CharField(max_length=200)
    quantity = models.PositiveIntegerField(default=1)
    total_price = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.product_name