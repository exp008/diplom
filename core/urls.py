from django.urls import path
from . import views

urlpatterns = [
    path('', views.my_account, name='my_account'),
    path('analytics/', views.analytics, name='analytics'),
    path('tools/', views.tools, name='tools'),
    path('top-up/', views.top_up, name='top_up'),
    path('about-investments/', views.about_investments, name='about_investments'),
    path('news/', views.news, name='news'),
]
