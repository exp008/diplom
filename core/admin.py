from django.contrib import admin
from .models import StockItem, StockUser, StockPortfolio, UserPay

admin.site.register(StockItem)
admin.site.register(StockUser)
admin.site.register(StockPortfolio)
admin.site.register(UserPay)
