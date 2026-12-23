import secrets

from django.contrib.auth.models import User
from django.db.models.signals import post_save, pre_save
from django.dispatch import receiver

from .models import Company


# Django flips _state.adding to False before post_save fires,
# so grab it here while it still tells us whether the row is new.
@receiver(pre_save, sender=User)
def remember_if_new(sender, instance, **kwargs):
    instance._is_new_user = instance._state.adding


@receiver(post_save, sender=User)
def create_company_profile(sender, instance, created, **kwargs):
    if not getattr(instance, "_is_new_user", created):
        return

    Company.objects.create(
        user=instance,
        company_name=instance.email or instance.username,
        api_key=secrets.token_urlsafe(32),
    )
