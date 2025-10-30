from django.db import models
from django.contrib.auth.models import User
from donor.models import  BloodDonation
# Create your models here.
class UserAccount(models.Model):
    USER_TYPES = [
        ('Donor', 'Donor'),
        ('Patient', 'Patient'),
         ('Admin', 'Admin'),
    ]

    BLOOD_GROUPS = [
        ('A+', 'A+'), ('A-', 'A-'),
        ('B+', 'B+'), ('B-', 'B-'),
        ('AB+', 'AB+'), ('AB-', 'AB-'),
        ('O+', 'O+'), ('O-', 'O-')
    ]
    GENDER_CHOICES = [
        ('Male', 'Male'),
        ('Female', 'Female'),
        ('Other', 'Other'),
    ]

    user = models.OneToOneField(User, related_name='account', on_delete=models.CASCADE )
    user_type = models.CharField(max_length=10, choices=USER_TYPES)
    age=models.PositiveIntegerField()
    blood_group = models.CharField(max_length=3, choices=BLOOD_GROUPS, blank=True, null=True)
    is_available = models.BooleanField(default=True)
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES, default='Male')
    birth_date = models.DateField(null=True, blank=True)
    profile_image=models.ImageField(default='account/images/default_pic.jpg',upload_to='account/media/uploads',null=True)
    address=models.CharField(max_length=200,null=True,blank=True)
    
    # def can_donate(self):
    #     # Check if a donor can donate again (3 months after last donation)
    #     try:
    #         last_donation = BloodDonation.objects.filter(donor=self).latest('donation_date')
    #         return last_donation.can_donate_again()
    #     except BloodDonation.DoesNotExist:
    #         return True  # If no donation record exists, the donor can donate
    # def can_donate(self):
    #   try:
    #     last_donation = BloodDonation.objects.filter(donor=self).latest('donation_date')
    #     if last_donation.status == 'Approved':
    #         return last_donation.can_donate_again()  # Restrict only if approved
    #     return True  # Available if rejected
    #   except BloodDonation.DoesNotExist:
    #     return True  # Available if no donation history

    def can_donate(self):
        try:
          # Fetch the latest donation
           last_donation = BloodDonation.objects.filter(donor=self).latest('donation_date')
        
           # Check the status of the latest donation
           if last_donation.status == 'Approved':
               return last_donation.can_donate_again()  # Restrict only if 3 months haven't passed
               
           return True  # Allow donations if rejected or pending
        except BloodDonation.DoesNotExist:
            return True  # Allow donations if no history exists
    def update_availability(self):
        try:
          # Fetch the latest donation for the donor
          latest_donation = BloodDonation.objects.filter(donor=self).latest('donation_date')
          print(f"Latest donation: {latest_donation.status} on {latest_donation.donation_date}")  
          # Determine availability based on the donation status and donation date
          if latest_donation.status == 'Approved':
            self.is_available = latest_donation.can_donate_again()  # Only available if enough time has passed
            print(f"Availability based on approval: {self.is_available}")
          else:
            self.is_available = True  # Available if the latest donation was not approved
            print("Donation not approved; setting is_available to True")
        except BloodDonation.DoesNotExist:
            # If no donation history exists, assume the donor is available
            print("No donation record found; setting is_available to True")
            self.is_available = True

        

        self.save()
        print(f"Donor {self.user.username} availability updated to: {self.is_available}")

    def __str__(self):
        return f"{self.user.username} ({self.user_type})"
