from django.contrib.auth.models import User
from django.db import transaction
from django.db.models.signals import m2m_changed, post_save
from django.dispatch import receiver

from .models import Post
from .tasks import send_new_post_notification, send_welcome_email_task


@receiver(m2m_changed, sender=Post.post_category.through)
def notify_about_new_post(sender, instance, **kwargs):
    if kwargs['action'] == 'post_add':
        transaction.on_commit(lambda: send_new_post_notification.delay(instance.pk))


@receiver(post_save, sender=User)
def notify_user_welcome(sender, instance, created, **kwargs):
    if created and instance.email:
        transaction.on_commit(lambda: send_welcome_email_task.delay(instance.pk))
