from django_filters import FilterSet, DateFilter, CharFilter, ModelChoiceFilter
from django import forms
from .models import Post, Category


class PostFilter(FilterSet):
    title = CharFilter(field_name='title', lookup_expr='icontains', label='Заголовок')
    category = ModelChoiceFilter(
        field_name='post_category',
        queryset=Category.objects.all(),
        label='Категория',
        empty_label='Все категории',
    )
    date_after = DateFilter(
        field_name='date_creation',
        lookup_expr='gte',
        label='Позже даты',
        widget=forms.DateInput(attrs={'type': 'date'}),
    )

    class Meta:
        model = Post
        fields = ['title', 'category', 'date_after']
