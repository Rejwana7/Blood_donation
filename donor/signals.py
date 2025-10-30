from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from .models import BloodDonation

# Signal to update donor availability after a donation is saved
@receiver(post_save, sender=BloodDonation)
def update_donor_availability(sender, instance, **kwargs):
    if hasattr(instance.donor, 'update_availability'):
        print(f"Post-save: Updating availability for {instance.donor.user.username}")
        instance.donor.update_availability()
    else:
        print("No update_availability method found for this donor")

@receiver(post_delete, sender=BloodDonation)
def handle_donation_deletion(sender, instance, **kwargs):
    if hasattr(instance.donor, 'update_availability'):
        print(f"Post-delete: Updating availability for {instance.donor.user.username}")
        instance.donor.update_availability()
    else:
        print("No update_availability method found for this donor")

# Connect the signals explicitly
post_save.connect(update_donor_availability, sender=BloodDonation)
post_delete.connect(handle_donation_deletion, sender=BloodDonation)        