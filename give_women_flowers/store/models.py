from django.utils import timezone
from django.db import models
from django.contrib.auth.models import AbstractUser

class CustomUser(AbstractUser):
    phone = models.CharField(max_length=20, blank=True, verbose_name='Телефон')

    class Meta:
        db_table = 'auth_user'  # используем ту же таблицу

    def __str__(self):
        return self.username

class Bouquet(models.Model):
    title = models.CharField(max_length=64)
    photo = models.ImageField(upload_to='bouquets/')
    price = models.DecimalField(max_digits=10, decimal_places=2)
    compound = models.TextField()
    description = models.TextField()
    is_popular = models.BooleanField(default=False) 
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    likes = models.IntegerField(default=0)

    def __str__(self):
        return self.title

class Order(models.Model):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, null=True)
    quantity = models.IntegerField()
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    order_date = models.DateTimeField(auto_now_add=True)
    order_status = models.CharField(max_length=64, default='В обработке')
    payment_id = models.CharField(max_length=64, null=True)
    payment_status = models.CharField(max_length=64, default='Не оплачено')
    payment_type = models.CharField(max_length=64, default='Карта')

    def __str__(self):
        return f"Order {self.id} by {self.user.username if self.user else 'Unknown user'}"

class BouquetOrderRelation(models.Model):
    bouquet = models.ForeignKey(Bouquet, on_delete=models.CASCADE, null=True)
    order = models.ForeignKey(Order, on_delete=models.CASCADE, null=True)

class BouquetCategory(models.Model):
    name = models.CharField(max_length=64)

    def __str__(self):
        return self.name

class BouquetCategoryRelation(models.Model):
    bouquet = models.ForeignKey(Bouquet, on_delete=models.CASCADE, null=True)
    bouquet_category = models.ForeignKey(BouquetCategory, on_delete=models.CASCADE, null=True)

class Review(models.Model):
    bouquet = models.ForeignKey(Bouquet, on_delete=models.CASCADE, null=True)
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, null=True)
    rating = models.IntegerField(choices=[(i, str(i)) for i in range(1, 6)])
    comment = models.TextField(max_length=1024)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Review for {self.bouquet.title if self.bouquet else 'Unknown'} by {self.user.username if self.user else 'Unknown'}"

class DeliveryDetail(models.Model):
    address = models.CharField(max_length=255)
    order = models.ForeignKey(Order, on_delete=models.CASCADE, null=True)
    delivery_date = models.DateTimeField(default=timezone.now)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)