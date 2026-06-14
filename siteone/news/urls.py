from django.urls import path
from . import views

urlpatterns = [
    path('', views.NewsHomeView.as_view(), name='news_home'), # изменил с функции на подкласс ListView
    # path('create', views.create, name='create'),
    path('create', views.ArticleCreateView.as_view(), name='create'),
    path('<slug:slug>/', views.NewsDetailView.as_view(), name='news-detail'),
    path('<int:pk>/update', views.NewsUpdateView.as_view(), name='news-update'),
    path('<int:pk>/delete', views.NewsDeleteView.as_view(), name='news-delete'),
]