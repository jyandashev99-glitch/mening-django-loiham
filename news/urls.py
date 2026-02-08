from django.urls import path
from . import views

urlpatterns = [
    path('', views.homepage, name='home'),
    path('news/<slug:slug>/', views.news_detail, name='news_detail'),
    path('contact/', views.contact_page, name='contact_page'),
]