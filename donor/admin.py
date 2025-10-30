from django.contrib import admin
from .models import BloodDonation,BloodStock,BloodRequest

# Register your models here.


class BloodDonationAdmin(admin.ModelAdmin):
    list_display = ('donor', 'blood_group', 'units', 'status', 'donation_date')
    actions = ['approve_donation', 'reject_donation']

    def save_model(self, request, obj, form, change):
      super().save_model(request, obj, form, change)
      if obj.status in ['Approved', 'Rejected']:
        print(f"Updating availability for donor: {obj.donor}")
        obj.donor.update_availability()
admin.site.register(BloodDonation,BloodDonationAdmin)
admin.site.register(BloodStock)


# BloodRequest admin
class BloodRequestAdmin(admin.ModelAdmin):
    list_display = ('donor', 'requested_for', 'blood_group', 'units', 'stock_requested', 'status', 'request_date')
    list_filter = ('blood_group', 'status', 'stock_requested')
    search_fields = ('donor__user__username', 'requested_for__user__username')

admin.site.register(BloodRequest)