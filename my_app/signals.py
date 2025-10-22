# signals.py

from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import HeartFailureTest, Notification

# Update in signals.py
from asgiref.sync import async_to_sync
from channels.layers import get_channel_layer

@receiver(post_save, sender=HeartFailureTest)
def notify_doctor_on_lab_test_save(sender, instance, created, **kwargs):
    if instance.status == 'lab_test_available':
        doctor = instance.doctor_in_charge
        if doctor:
            message = f"Lab test results are available for Test: {instance.id}"
            Notification.objects.create(
                recipient=doctor,
                message=message
            )

            # Send WebSocket message
            channel_layer = get_channel_layer()
            async_to_sync(channel_layer.group_send)(
                f"user_{doctor.id}",
                {
                    'type': 'send_notification',
                    'message': message
                }
            )
