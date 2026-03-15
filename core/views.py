from django.shortcuts import render, redirect
from django.utils import timezone
from django.contrib.auth.decorators import login_required
from .models import StockItem, StockUser

@login_required
def my_account(request):
    error_message = None
    if request.method == 'POST':
        action = request.POST.get('action')
        if action == 'add':
            title = request.POST.get('title')
            open_price = request.POST.get('open_price')
            close_price = request.POST.get('close_price')

            if title and open_price and close_price:
                try:
                    open_price_f = float(open_price)
                    close_price_f = float(close_price)

                    # Use get_or_create to avoid duplicate slugs crashing the app
                    stock, created = StockItem.objects.get_or_create(
                        slug=title.lower(),
                        defaults={
                            'title': title.upper(),
                            'category': 'Акции',
                            'open_price': open_price_f,
                            'close_price': close_price_f,
                        }
                    )

                    # Update prices if it already existed but user wants to "add" it with new prices
                    if not created:
                        stock.open_price = open_price_f
                        stock.close_price = close_price_f
                        stock.save()

                    # Link it to the user if not already linked
                    StockUser.objects.get_or_create(id_stock=stock, id_user=request.user)
                except ValueError:
                    error_message = "Пожалуйста, введите корректные числовые значения для цены."

        elif action == 'delete':
            stock_id = request.POST.get('stock_id')
            if stock_id:
                # Remove the link between the user and the stock
                StockUser.objects.filter(id_stock_id=stock_id, id_user=request.user).delete()

        if not error_message:
            return redirect('my_account')

    # Get all stocks linked to the current user
    user_stocks = StockItem.objects.filter(stockuser__id_user=request.user)

    return render(request, 'core/my_account.html', {'stocks': user_stocks, 'error_message': error_message})

@login_required
def analytics(request):
    chart_data = {
        'labels': ['Янв', 'Фев', 'Мар', 'Апр', 'Май', 'Июн', 'Июл'],
        'values': [10000, 10500, 10200, 11000, 11500, 11800, 12450]
    }
    asset_distribution = {
        'labels': ['Акции', 'Облигации', 'Кэш', 'Крипта'],
        'values': [55, 20, 15, 10]
    }
    return render(request, 'core/analytics.html', {'chart_data': chart_data, 'asset_distribution': asset_distribution})

@login_required
def tools(request):
    trading_tools = [
        {"name": "Нейросетевой Прогноз", "icon": "bi-cpu", "description": "Предсказание трендов на основе глубокого обучения.", "status": "Активно"},
        {"name": "Скользящие Средние (SMA)", "icon": "bi-graph-up", "description": "Классический индикатор для определения направления тренда.", "status": "Доступно"},
        {"name": "Индекс Относительной Силы (RSI)", "icon": "bi-speedometer2", "description": "Измерение скорости и изменения ценовых движений.", "status": "Доступно"},
        {"name": "Полосы Боллинджера", "icon": "bi-bounding-box", "description": "Анализ волатильности рынка и потенциальных разворотов.", "status": "В разработке"},
    ]
    return render(request, 'core/tools.html', {'tools': trading_tools})

@login_required
def top_up(request):
    success_message = None
    if request.method == 'POST':
        amount = request.POST.get('amount')
        if amount:
            success_message = f"Заявка на пополнение на сумму ${amount} успешно создана!"

    return render(request, 'core/top_up.html', {'success_message': success_message})

@login_required
def about_investments(request):
    articles = [
        {"title": "Что такое фондовый рынок?", "summary": "Базовые концепции и принципы работы фондовой биржи для новичков. Узнайте, как формируются цены на активы.", "level": "Новичок", "time": "5 мин"},
        {"title": "Как работают нейросети в трейдинге", "summary": "Обзор архитектуры LSTM и других моделей глубокого обучения для предсказания временных рядов финансовых рынков.", "level": "Продвинутый", "time": "15 мин"},
        {"title": "Основы технического анализа", "summary": "Как читать японские свечи, понимать объемы торгов и использовать уровни поддержки и сопротивления.", "level": "Средний", "time": "10 мин"}
    ]
    return render(request, 'core/about_investments.html', {'articles': articles})

@login_required
def news(request):
    news_items = [
        {"title": "ФРС сохранила базовую ставку без изменений", "date": "Сегодня, 14:30", "category": "Макроэкономика", "summary": "Федеральная резервная система США решила оставить базовую процентную ставку на уровне 5,25-5,5% годовых."},
        {"title": "Отчет Apple превзошел ожидания аналитиков", "date": "Вчера, 21:00", "category": "Компании", "summary": "Выручка компании в минувшем квартале выросла на 8%, в основном за счет сильных продаж сервисов."},
        {"title": "Биткоин тестирует уровень $65,000", "date": "2 дня назад", "category": "Криптовалюты", "summary": "Главная криптовалюта продолжает восходящий тренд на фоне одобрения новых ETF фондов."}
    ]
    return render(request, 'core/news.html', {'news_items': news_items})
