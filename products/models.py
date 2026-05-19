from django.db import models

class Customer(models.Model):
    name = models.CharField(max_length=100, verbose_name="Mijoz ismi")
    email = models.EmailField(verbose_name="Email")

    def __str__(self):
        return self.name


class Product(models.Model):
    name = models.CharField(max_length=100, verbose_name="Mahsulot nomi")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Narxi")

    def __str__(self):
        return self.name


class Order(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, verbose_name="Mijoz")
    product = models.ForeignKey(Product, on_delete=models.CASCADE, verbose_name="Mahsulot")
    quantity = models.IntegerField(verbose_name="Soni")

    def __str__(self):
        return f"{self.customer} - {self.product}"


# Create your models here.
