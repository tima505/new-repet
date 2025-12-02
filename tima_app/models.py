from django.db import models

class tima_product (models.Model):
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10,decimal_places=2,blank=True,null=True)
    description = models.TextField()
    rang = models.TextField()
    device= models.TextField()

    def __str__(self):
        return self.name


class timas_prod (models.Model):
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='products/')

    def __str__(self):
        return self.name


class Category (models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class tima3 (models.Model):
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='products/')
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    



class test (models.Model):
    name = models.CharField(max_length=100)

