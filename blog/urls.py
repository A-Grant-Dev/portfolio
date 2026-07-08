from django.urls import path
from . import views
from .feeds import BlogFeed

urlpatterns = [
    path('', views.blog_list, name='blog_list'),
    path('feed/', BlogFeed(), name='blog_feed'),
    path('<slug:slug>/', views.blog_detail, name='blog_detail'),
]
