from django.db import models

# Create your models here.
class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name
    

class Unit(models.Model):
    name = models.CharField(max_length=20)

    def __str__(self):
        return self.name
    

class Product(models.Model):
    name = models.CharField(max_length=255)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null = True)
    unit = models.ForeignKey(Unit, on_delete=models.SET_NULL, null = True)

    def __str__(self):
        return self.name
    

class Supplier(models.Model):
    name = models.CharField(max_length=255)
    contact = models.CharField(max_length=20, blank=True)

    def __str__(self):
        return self.name
    

class StockEntry(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='stocEntry')
    supplier = models.ForeignKey(Supplier, on_delete=models.SET_NULL, null=True, blank=True)
    quantity = models.PositiveIntegerField()
    price_per_unit = models.DecimalField(max_digits=10, decimal_places=2)
    date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"Entry {self.product.name} - {self.quantity}"
    


class Sale(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='sale')
    quantity = models.PositiveIntegerField()
    price_per_unit = models.DecimalField(max_digits=10, decimal_places=2)
    date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"Sale {self.product.name}- {self.quantity}"
    

class Return(models.Model):
    RETURN_TYPE_CHOICES = [
        ('client', 'Client Return'),
        ('internal', 'Internal Return'),
    ]
     
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()
    reason = models.CharField(max_length=255, blank=True)
    return_type = models.CharField(max_length=10, choices=RETURN_TYPE_CHOICES)
    date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"Return {self.product.name} - {self.quantity}"


class Inventory(models.Model):
    product = models.OneToOneField(Product, on_delete=models.CASCADE)
    quantity = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.product.name} - {self.quantity} left"


class ProductMovementLog(models.Model):
    MOVEMENT_TYPE_CHOICES = [
        ('incoming', 'Incoming'),
        ('sale', 'Sale'),
        ('return', 'Return'),
    ]
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    movement_type = models.CharField(max_length=10, choices=MOVEMENT_TYPE_CHOICES)
    quantity = models.IntegerField()
    date = models.DateTimeField(auto_now_add=True)
    note = models.TextField(blank=True)

    def __str__(self):
        return f"{self.get_movement_type_display()} - {self.product.name} - {self.quantity}"