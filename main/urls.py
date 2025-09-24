# main/urls.py

from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('about/', views.about, name='about'),
    path("contact/", views.contact, name="contact"),
    path('services/', views.service, name='services'),
    path('prices/', views.prices, name='prices'),
    path('services/diplom/', views.diplom, name='diplom'),
    path('services/kurs/', views.kurs, name='kurs'),
    path('services/slides/', views.slides, name='slides'),
    path('services/text_check/', views.text_check, name='text_check'),
    path('services/diplom/', views.diplom, name='diplom'),
    path('services/guidelines/', views.guidelines, name='guidelines'),
    path('services/topics/', views.topics, name='topics'),
    path('kurs/ish', views.kurs_ishi, name='kurs_ishi'),
    path('kurs/tartibi', views.kurs_ishi_tartibi, name='kurs_ishi_tartibi'),
    path('salyad/tayyorlash/', views.salyad_tayyorlash, name='salyad_tayyorlash'),
    path('salyad/maslahatlar/', views.salyad_maslahatlar, name='salyad_maslahatlar'),
    path('services/d/', views.d, name='d'),
    path('services/k/', views.k, name='k'),
    path('services/s/', views.s, name='s'),
    path('services/di/', views.di_page, name='di'),  # di.html
    path('services/ku/', views.ku_page, name='ku'),  # ku.html
    path('services/sl/', views.sl_page, name='sl'),  # sl.html
]
