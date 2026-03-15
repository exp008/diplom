import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'diplom.settings')
django.setup()

from django.contrib.auth.models import User
from core.models import StockItem, StockUser

user, created = User.objects.get_or_create(username='admin')
if created:
    user.set_password('admin')
    user.email = 'admin@example.com'
    user.is_superuser = True
    user.is_staff = True
    user.save()
    print("Superuser 'admin' created with password 'admin'")
else:
    print("Superuser 'admin' already exists")

# Populate some dummy stocks if none exist
if not StockUser.objects.filter(id_user=user).exists():
    dummy_stocks = [
        {"title": "AAPL", "open": 150.00, "close": 155.00},
        {"title": "MSFT", "open": 300.00, "close": 305.00},
        {"title": "GOOGL", "open": 2800.00, "close": 2850.00},
    ]
    for ds in dummy_stocks:
        stock = StockItem.objects.create(
            title=ds['title'],
            slug=ds['title'].lower(),
            category='Акции',
            open_price=ds['open'],
            close_price=ds['close']
        )
        StockUser.objects.create(id_stock=stock, id_user=user)
    print("Created initial dummy stocks for admin.")
else:
    print("Dummy stocks already exist for admin.")
