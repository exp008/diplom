from django.db import models
from django.contrib.auth.models import User

class StockItem(models.Model):
    title = models.CharField(max_length=255)
    meta_title = models.CharField(max_length=255, blank=True, null=True)
    slug = models.SlugField(unique=True)
    category = models.CharField(max_length=255)
    open_price = models.DecimalField(max_digits=15, decimal_places=2)
    close_price = models.DecimalField(max_digits=15, decimal_places=2)
    sale_at = models.DateTimeField(blank=True, null=True)
    buy_at = models.DateTimeField(blank=True, null=True)

    def __str__(self):
        return self.title

class StockUser(models.Model):
    id_stock = models.ForeignKey(StockItem, on_delete=models.CASCADE)
    id_user = models.ForeignKey(User, on_delete=models.CASCADE)

    class Meta:
        unique_together = ('id_stock', 'id_user')

class StockPortfolio(models.Model):
    stock_id = models.ForeignKey(StockItem, on_delete=models.CASCADE)
    currency = models.CharField(max_length=10)
    price = models.DecimalField(max_digits=15, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)
    delete_at = models.DateTimeField(blank=True, null=True)
    quantity = models.PositiveIntegerField()

class UserPay(models.Model):
    user_id = models.ForeignKey(User, on_delete=models.CASCADE)
    payment_type = models.CharField(max_length=255)
    acquiring = models.CharField(max_length=255)
