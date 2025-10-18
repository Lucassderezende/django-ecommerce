from django.db import models

class Products(models.Model):
    title = models.CharField(max_length=250)
    price = models.FloatField()
    discount_price = models.FloatField()
    category = models.CharField(max_length=250)
    description = models.TextField()
    images = models.ImageField(upload_to='products/', blank=True, null=True)
    
    def __str__(self):
        return self.title
    
class Order(models.Model):
    items = models.CharField(max_length=1000)
    name = models.CharField(max_length=200)
    email = models.CharField(max_length=200)
    address = models.CharField(max_length=1000)
    city = models.CharField(max_length=200)
    state = models.CharField(max_length=200)
    cep = models.CharField(max_length=200)
    total = models.CharField(max_length=200)
    