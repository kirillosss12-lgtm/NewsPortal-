import datetime
from celery import shared_task
from django.conf import settings
from django.contrib.auth.models import User
from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string
from django.utils import timezone

from .models import Category, Post


@shared_task
def send_welcome_email_task(user_id):
    user = User.objects.get(pk=user_id)
    if not user.email:
        return

    html_content = render_to_string(
        'email/welcome_email.html',
        {
            'username': user.username,
            'site_url': settings.SITE_URL,
        }
    )
    msg = EmailMultiAlternatives(
        subject='Добро пожаловать на News Portal!',
        body=f'Привет, {user.username}! Спасибо за регистрацию на News Portal.',
        from_email=settings.DEFAULT_FROM_EMAIL,
        to=[user.email],
    )
    msg.attach_alternative(html_content, 'text/html')
    msg.send()


@shared_task
def send_new_post_notification(post_id):
    post = Post.objects.get(pk=post_id)
    categories = post.post_category.all()
    subscribers = set()

    for category in categories:
        subscribers.update(category.subscribers.all())

    for user in subscribers:
        if not user.email:
            continue
        html_content = render_to_string(
            'email/new_post_email.html',
            {
                'username': user.username,
                'title': post.title,
                'text': post.preview(),
                'link': f'{settings.SITE_URL}{post.get_absolute_url()}',
            }
        )
        msg = EmailMultiAlternatives(
            subject=post.title,
            body='',
            from_email=settings.DEFAULT_FROM_EMAIL,
            to=[user.email],
        )
        msg.attach_alternative(html_content, 'text/html')
        msg.send()


@shared_task
def weekly_newsletter():
    today = timezone.now()
    last_week = today - datetime.timedelta(days=7)
    posts = Post.objects.filter(date_creation__gte=last_week)

    if not posts.exists():
        return

    categories = set(posts.values_list('post_category__name', flat=True))
    subscribers = set(
        Category.objects.filter(name__in=categories).values_list('subscribers__email', flat=True)
    )

    for email in subscribers:
        if not email:
            continue
        user_posts = posts.filter(post_category__subscribers__email=email).distinct()
        if not user_posts.exists():
            continue

        html_content = render_to_string(
            'email/weekly_posts_email.html',
            {
                'site_url': settings.SITE_URL,
                'posts': user_posts,
            }
        )
        msg = EmailMultiAlternatives(
            subject='Статьи за неделю по вашим подпискам',
            body='',
            from_email=settings.DEFAULT_FROM_EMAIL,
            to=[email],
        )
        msg.attach_alternative(html_content, 'text/html')
        msg.send()
