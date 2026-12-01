from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import Pro


@receiver(post_save, sender=User)
def addprofile(sender, instance, created, **kwargs):
    if created:
        Pro.objects.create(user=instance)