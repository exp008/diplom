from django.shortcuts import render
from django.utils import timezone
from .models import StockItem

def my_account(request):
    dummy_data = [
        {"title": "AAPL", "open_price": 150.00, "close_price": 155.00},
        {"title": "MSFT", "open_price": 300.00, "close_price": 305.00},
        {"title": "GOOGL", "open_price": 2800.00, "close_price": 2850.00},
    ]
    return render(request, 'core/my_account.html', {'stocks': dummy_data})

def analytics(request):
    return render(request, 'core/analytics.html')

def tools(request):
    return render(request, 'core/tools.html')

def top_up(request):
    return render(request, 'core/top_up.html')

def about_investments(request):
    return render(request, 'core/about_investments.html')

def news(request):
    return render(request, 'core/news.html')
