from django.db import models

class Client(models.Model):
    name = models.CharField(max_length=200)
    phone = models.CharField(max_length=50)

    def __str__(self):
        return self.name

class Service(models.Model):
    client = models.ForeignKey(Client, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    is_paid = models.BooleanField(default=False)

    def __str__(self):
        return self.title
