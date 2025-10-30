from django.db import models

# Create your models here.
from django.db import models
from donor.models import  BloodStock
from django.db.models import Sum


# Create your models here.
class PatientBloodRequest(models.Model):
    patient = models.ForeignKey('account.UserAccount', on_delete=models.CASCADE, related_name="blood_requests")
    blood_group = models.CharField(max_length=3, choices=[
        ('A+', 'A+'), ('B+', 'B+'), ('O+', 'O+'), ('AB+', 'AB+'),
        ('A-', 'A-'), ('B-', 'B-'), ('O-', 'O-'), ('AB-', 'AB-')
    ])
    donor = models.ForeignKey('account.UserAccount', on_delete=models.CASCADE, related_name="donor_requests", null=True, blank=True)
    units = models.PositiveIntegerField()
    status = models.CharField(max_length=10, choices=[
        ('Pending', 'Pending'), 
        ('Approved', 'Approved'), 
        ('Rejected', 'Rejected')
    ], default='Pending')
    request_date = models.DateField(auto_now_add=True)
    original_stock_units = models.IntegerField(null=True, blank=True)  # Store original stock units

    def save(self, *args, **kwargs):
      # Automatically set the blood group based on the patient's profile
      if not self.blood_group:
        self.blood_group = self.patient.blood_group

    #   # If the request is "Pending" and original_stock_units is not set, fetch stock
    #   if self.status == 'Pending' and self.original_stock_units is None:
    #     blood_stock = BloodStock.objects.filter(blood_group=self.blood_group).first()
    #     if blood_stock:
    #         self.original_stock_units = blood_stock.units  # Save the original stock units

      # Call the parent save method once
      super().save(*args, **kwargs)
    def __str__(self):
        return f"Request from {self.patient.user.username} for {self.blood_group} ({self.status})"

    def approve_request(self):
        """Approve the request and update stock."""
        try:
            stock = BloodStock.objects.get(blood_group=self.blood_group)
            if stock.units >= self.units:
                stock.units -= self.units
                stock.save()
                self.status = 'Approved'
                self.save()
                return True
            else:
                return False  # Not enough units in stock
        except BloodStock.DoesNotExist:
            return False  # Stock for the blood group does not exist
   

    def reject_request(self):
        """Reject the request."""
        self.status = 'Rejected'
        self.save()



class PatientReview(models.Model):
    patient = models.ForeignKey('account.UserAccount', on_delete=models.CASCADE, related_name='review')
    review_text = models.TextField()
    rating = models.PositiveSmallIntegerField(choices=[(i, i) for i in range(1, 6)])  # Ratings from 1 to 5
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Review by {self.donor.user.username} - {self.rating} stars"
    