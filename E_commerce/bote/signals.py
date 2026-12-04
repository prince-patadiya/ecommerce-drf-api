from django.db.models.signals import post_save
from django.dispatch import receiver
from django.core.mail import send_mail
from .models import Order


@receiver(post_save, sender=Order)
def send_order_email(sender, instance, created, **kwargs):
    if created and instance.user.email:
        subject = "Order Confirmation"
        message = f"Thank you {instance.user.username}, your order # {instance.id} is placed"
        from_email = "admin@ecommerce.com"
        recipient_list = [instance.user.email]

        send_mail(subject, message, from_email, recipient_list)
       