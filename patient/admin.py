from django.contrib import admin

from .models import PatientBloodRequest

# Register your models here.

class PatientBloodRequestAdmin(admin.ModelAdmin):
    list_display = ('patient', 'blood_group', 'units', 'status', 'original_stock_units')
    fields = ('patient', 'blood_group', 'units', 'status', 'original_stock_units')

admin.site.register(PatientBloodRequest, PatientBloodRequestAdmin)