from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import User, ActivityLog


@receiver(post_save, sender=User)
def create_employee_activity(
    sender,
    instance,
    created,
    **kwargs
):

    if created:

        ActivityLog.objects.create(
            message=(
                f"Employee "
                f"{instance.username} "
                f"was created."
            )
        )