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
    chart_data = {
        'labels': ['Янв', 'Фев', 'Мар', 'Апр', 'Май', 'Июн', 'Июл'],
        'values': [10000, 10500, 10200, 11000, 11500, 11800, 12450]
    }
    asset_distribution = {
        'labels': ['Акции', 'Облигации', 'Кэш', 'Крипта'],
        'values': [55, 20, 15, 10]
    }
    return render(request, 'core/analytics.html', {'chart_data': chart_data, 'asset_distribution': asset_distribution})

def tools(request):
    trading_tools = [
        {"name": "Нейросетевой Прогноз", "icon": "bi-cpu", "description": "Предсказание трендов на основе глубокого обучения.", "status": "Активно"},
        {"name": "Скользящие Средние (SMA)", "icon": "bi-graph-up", "description": "Классический индикатор для определения направления тренда.", "status": "Доступно"},
        {"name": "Индекс Относительной Силы (RSI)", "icon": "bi-speedometer2", "description": "Измерение скорости и изменения ценовых движений.", "status": "Доступно"},
        {"name": "Полосы Боллинджера", "icon": "bi-bounding-box", "description": "Анализ волатильности рынка и потенциальных разворотов.", "status": "В разработке"},
    ]
    return render(request, 'core/tools.html', {'tools': trading_tools})

def top_up(request):
    success_message = None
    if request.method == 'POST':
        amount = request.POST.get('amount')
        if amount:
            success_message = f"Заявка на пополнение на сумму ${amount} успешно создана!"

    return render(request, 'core/top_up.html', {'success_message': success_message})

def about_investments(request):
    articles = [
        {"title": "Что такое фондовый рынок?", "summary": "Базовые концепции и принципы работы фондовой биржи для новичков. Узнайте, как формируются цены на активы.", "level": "Новичок", "time": "5 мин"},
        {"title": "Как работают нейросети в трейдинге", "summary": "Обзор архитектуры LSTM и других моделей глубокого обучения для предсказания временных рядов финансовых рынков.", "level": "Продвинутый", "time": "15 мин"},
        {"title": "Основы технического анализа", "summary": "Как читать японские свечи, понимать объемы торгов и использовать уровни поддержки и сопротивления.", "level": "Средний", "time": "10 мин"}
    ]
    return render(request, 'core/about_investments.html', {'articles': articles})

def news(request):
    news_items = [
        {"title": "ФРС сохранила базовую ставку без изменений", "date": "Сегодня, 14:30", "category": "Макроэкономика", "summary": "Федеральная резервная система США решила оставить базовую процентную ставку на уровне 5,25-5,5% годовых."},
        {"title": "Отчет Apple превзошел ожидания аналитиков", "date": "Вчера, 21:00", "category": "Компании", "summary": "Выручка компании в минувшем квартале выросла на 8%, в основном за счет сильных продаж сервисов."},
        {"title": "Биткоин тестирует уровень $65,000", "date": "2 дня назад", "category": "Криптовалюты", "summary": "Главная криптовалюта продолжает восходящий тренд на фоне одобрения новых ETF фондов."}
    ]
    return render(request, 'core/news.html', {'news_items': news_items})
