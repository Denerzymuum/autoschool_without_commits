from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_view, name='twokurs_home'),
    path('instructors', views.InstructorsHomeView.as_view(), name='instructors'),
    path('autopark', views.CarsHomeView.as_view(), name='autopark'),
    path('instructors/<int:pk>/', views.InstructorsDetailView.as_view(), name='instructor-details'),
    path('autopark/<int:pk>/', views.CarsDetailView.as_view(), name='auto-details'),
    path('categories', views.CategoryHomeView.as_view(), name='categories'),
    path('create_review', views.ReviewListAndCreateView.as_view(), name='create_review'),
    path('schedule', views.schedule_view, name='schedule'),
    path('question-answer', views.QuestionListAndCreateView.as_view(), name='question-answer'),
    path('offices', views.OfficesHomeView.as_view(), name='offices'),


    path('category-details/<int:pk>/', views.CategoryDetailView.as_view(), name='category-details'),

]