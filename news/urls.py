from django.urls import path
from .views import (
    NewsListView,
    NewsSearchView,
    PostDetailView,
    NewsCreateView,
    ArticleCreateView,
    PostUpdateView,
    PostDeleteView,
    CategoryListView,
    subscribe,
    unsubscribe,
    upgrade_me,
)

urlpatterns = [
    path('', NewsListView.as_view(), name='news_list'),
    path('search/', NewsSearchView.as_view(), name='news_search'),
    path('<int:pk>/', PostDetailView.as_view(), name='post_detail'),
    path('create/', NewsCreateView.as_view(), name='news_create'),
    path('articles/create/', ArticleCreateView.as_view(), name='article_create'),
    path('<int:pk>/edit/', PostUpdateView.as_view(), name='post_edit'),
    path('<int:pk>/delete/', PostDeleteView.as_view(), name='post_delete'),
    path('categories/<int:pk>/', CategoryListView.as_view(), name='category_list'),
    path('categories/<int:pk>/subscribe/', subscribe, name='subscribe'),
    path('categories/<int:pk>/unsubscribe/', unsubscribe, name='unsubscribe'),
    path('upgrade/', upgrade_me, name='upgrade'),
]
