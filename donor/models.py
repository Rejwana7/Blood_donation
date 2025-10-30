from django.db import models
from django.contrib.auth.models import User
from datetime import timedelta
# from account.models import UserAccount
from django.utils import timezone
from django.db.models.signals import post_save ,post_delete # Import the post_save signal
from django.dispatch import receiver

# Create your models here.
# Donation Model: To track donation details
class BloodDonation(models.Model):

    
    donor = models.ForeignKey('account.UserAccount', on_delete=models.CASCADE)
    blood_group = models.CharField(max_length=3, choices=[('A+', 'A+'), ('B+', 'B+'), ('O+', 'O+'), ('AB+', 'AB+'), ('A-', 'A-'), ('B-', 'B-'), ('O-', 'O-'), ('AB-', 'AB-')])
    units = models.PositiveIntegerField()
    status = models.CharField(max_length=10, choices=[('Pending', 'Pending'), ('Approved', 'Approved'), ('Rejected', 'Rejected')], default='Pending')
    donation_date = models.DateField(auto_now_add=True)
    
    def can_donate_again(self):
        # Only allows donation after 3 months since the last donation
        return self.donation_date + timedelta(days=90) <= timezone.now().date()

    def __str__(self):
      return f"{self.donor.user.username} - {self.blood_group} ({self.status})"
    # def Update_stock_on_approval(self):
    #     if self.status == 'Approved':
    #       print(f"Approving donation: {self.blood_group} - {self.units} units")
    #       stock, created = BloodStock.objects.get_or_create(blood_group=self.blood_group)
    #       print(f"Created new stock: {created}")  # Debugging line to check if new stock is created
    #       stock.units += self.units
    #       stock.save()
    #       print(f"Updated stock: {stock.blood_group} - {stock.units} units")

    def Update_stock_on_approval(self):
      if self.status == 'Approved':
        print(f"Approving donation: {self.blood_group} - {self.units} units")
        stock, created = BloodStock.objects.get_or_create(blood_group=self.blood_group)
        if created:
            print(f"New stock created for {self.blood_group}")
        else:
            print(f"Existing stock found for {self.blood_group}")
        stock.units += self.units
        stock.save()
        print(f"Updated stock: {stock.blood_group} - {stock.units} units")

# @receiver(post_save, sender=BloodDonation)
# def update_donor_availability(sender, instance, **kwargs):
#     # Update donor availability after a donation is saved or updated
#     from account.models import UserAccount  # Lazy import
#     if instance.status in ['Approved', 'Rejected']:
#         instance.donor.update_availability()
# @receiver(post_save, sender=BloodDonation)
# def update_donor_availability(sender, instance, **kwargs):
#     if hasattr(instance.donor, 'update_availability'):
#         print(f"Post-save: Updating availability for {instance.donor.user.username}")
#         instance.donor.update_availability()

# @receiver(post_delete, sender=BloodDonation)
# def handle_donation_deletion(sender, instance, **kwargs):
#     if hasattr(instance.donor, 'update_availability'):
#         print(f"Post-delete: Updating availability for {instance.donor.user.username}")
#         instance.donor.update_availability()
class BloodStock(models.Model):
    blood_group = models.CharField(max_length=3, unique=True, choices=[
        ('A+', 'A+'), ('B+', 'B+'), ('O+', 'O+'), ('AB+', 'AB+'),
        ('A-', 'A-'), ('B-', 'B-'), ('O-', 'O-'), ('AB-', 'AB-')
    ])
    units = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"{self.blood_group} - {self.units} units"

   
# class BloodRequest(models.Model):

    
#     donor = models.ForeignKey('account.UserAccount', on_delete=models.CASCADE, related_name="made_requests")
#     requested_donor = models.ForeignKey('account.UserAccount', on_delete=models.CASCADE, null=True, blank=True,related_name="received_requests")
#     blood_group = models.CharField(max_length=3, choices=[('A+', 'A+'), ('B+', 'B+'), ('O+', 'O+'), ('AB+', 'AB+'), ('A-', 'A-'), ('B-', 'B-'), ('O-', 'O-'), ('AB-', 'AB-')])
#     units = models.PositiveIntegerField()

#     stock_requested = models.BooleanField(default=False)
#     status = models.CharField(max_length=10, choices=[('Pending', 'Pending'), ('Approved', 'Approved'), ('Rejected', 'Rejected')], default='Pending')
#     request_date = models.DateField(auto_now_add=True)

#     def __str__(self):
#         if self.stock_requested:
#             return f"Request from {self.donor.user.username} to STOCK for {self.blood_group} ({self.status})"
#         return f"Request from {self.donor.user.username} to {self.requested_donor.user.username} for {self.blood_group} ({self.status})"
#     def approve_request(self):
#         """Update stock and approve the request."""
#         if self.stock_requested:
#            try:
#             # Check if stock exists for the requested blood group
#              stock = BloodStock.objects.get(blood_group=self.blood_group)
#              if stock.units >= self.units:  # Check if there are enough units
#                 stock.units -= self.units  # Reduce the stock by the requested units
#                 stock.save()  # Save updated stock
#                 self.status = 'Approved'  # Mark the request as approved
#                 self.save()  # Save updated request
#                 return True  # Approval successful
#              else:
#                 return False  # Not enough units in stock
#            except BloodStock.DoesNotExist:  # If no stock is found for the requested blood group
#               return False  # Stock not found, approval cannot happen
#         else:
#         # If not a stock request, approve it directly (e.g., for a donation request)
#            self.status = 'Approved'
#            self.save()
#            return True
#     def is_from_stock(self):
#         return self.requested_donor is None  # No donor means the request is from stock    

# class BloodRequest(models.Model):
#     donor = models.ForeignKey('account.UserAccount', on_delete=models.CASCADE, related_name="made_requests")
#     requested_donor = models.ForeignKey('account.UserAccount', on_delete=models.CASCADE, null=True, blank=True, related_name="received_requests")
    
#     # নতুন ফিল্ড: অন্য কারো জন্য Stock request করতে চাইলে
#     requested_for = models.ForeignKey(
#         'account.UserAccount',
#         on_delete=models.CASCADE,
#         null=True,
#         blank=True,
#         related_name="requests_from_others"
#     )

#     blood_group = models.CharField(max_length=3, choices=[('A+', 'A+'), ('B+', 'B+'), ('O+', 'O+'), ('AB+', 'AB+'),
#                                                           ('A-', 'A-'), ('B-', 'B-'), ('O-', 'O-'), ('AB-', 'AB-')])
#     units = models.PositiveIntegerField()

#     stock_requested = models.BooleanField(default=False)
#     status = models.CharField(max_length=10, choices=[('Pending', 'Pending'), ('Approved', 'Approved'), ('Rejected', 'Rejected')], default='Pending')
#     request_date = models.DateField(auto_now_add=True)

#     def __str__(self):
#         if self.stock_requested:
#             if self.requested_for:
#                 return f"Request from {self.donor.user.username} for {self.requested_for.user.username} from STOCK for {self.blood_group} ({self.status})"
#             return f"Request from {self.donor.user.username} to STOCK for {self.blood_group} ({self.status})"
#         return f"Request from {self.donor.user.username} to {self.requested_donor.user.username} for {self.blood_group} ({self.status})"

#     def approve_request(self):
#         if self.stock_requested:
#             try:
#                 stock = BloodStock.objects.get(blood_group=self.blood_group)
#                 if stock.units >= self.units:
#                     stock.units -= self.units
#                     stock.save()
#                     self.status = 'Approved'
#                     self.save()
#                     return True
#                 else:
#                     return False
#             except BloodStock.DoesNotExist:
#                 return False
#         else:
#             self.status = 'Approved'
#             self.save()
#             return True

#     def is_from_stock(self):
#         return self.requested_donor is None



class BloodRequest(models.Model):
    donor = models.ForeignKey('account.UserAccount', on_delete=models.CASCADE, related_name="made_requests")
    requested_donor = models.ForeignKey('account.UserAccount', on_delete=models.CASCADE, null=True, blank=True, related_name="received_requests")
    requested_for = models.ForeignKey('account.UserAccount', on_delete=models.CASCADE, null=True, blank=True, related_name="requests_from_others")
    # Add an optional unregistered patient field
    unregistered_patient_name = models.CharField(max_length=150, null=True, blank=True)

    BLOOD_CHOICES = [
        ('A+', 'A+'), ('A-', 'A-'),
        ('B+', 'B+'), ('B-', 'B-'),
        ('O+', 'O+'), ('O-', 'O-'),
        ('AB+', 'AB+'), ('AB-', 'AB-'),
    ]
    blood_group = models.CharField(max_length=3, choices=BLOOD_CHOICES)
    units = models.PositiveIntegerField()
    stock_requested = models.BooleanField(default=False)
    status = models.CharField(max_length=10, choices=[('Pending','Pending'), ('Approved','Approved'), ('Rejected','Rejected')], default='Pending')
    request_date = models.DateField(auto_now_add=True)

    def __str__(self):
        if self.stock_requested:
            if self.requested_for:
                return f"Request from {self.donor.user.username} for {self.requested_for.user.username} from STOCK for {self.blood_group} ({self.status})"
            if self.unregistered_patient_name:
                return f"Request from {self.donor.user.username} for {self.unregistered_patient_name} from STOCK for {self.blood_group} ({self.status})"
            return f"Request from {self.donor.user.username} to STOCK for {self.blood_group} ({self.status})"
        return f"Request from {self.donor.user.username} to {self.requested_donor.user.username} for {self.blood_group} ({self.status})"

    def approve_request(self):
        try:
            stock = BloodStock.objects.get(blood_group=self.blood_group)
            if stock.units >= self.units:
                stock.units -= self.units
                stock.save()
                self.status = 'Approved'
                self.save()
                return True
            else:
                return False
        except BloodStock.DoesNotExist:
            return False
    def is_from_stock(self):
        return self.requested_donor is None
class DonorReview(models.Model):
    donor = models.ForeignKey('account.UserAccount', on_delete=models.CASCADE, related_name='reviews')
    review_text = models.TextField()
    rating = models.PositiveSmallIntegerField(choices=[(i, i) for i in range(1, 6)])  # Ratings from 1 to 5
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Review by {self.donor.user.username} - {self.rating} stars"
    