from django.urls import path

from .views import all_news, news_by_category, news_detail, add_news

urlpatterns = [
    path('', all_news, name='all_news'),
    path("news/add/", add_news, name="add_news"),
    path('category/<int:category_id>/', news_by_category, name="news_by_category"),
    path('news/<int:pk>/', news_detail, name="news_detail"),
]