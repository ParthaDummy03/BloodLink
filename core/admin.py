from django.contrib import admin
from .models import Donor, BloodRequest, BloodBank, BloodStock


@admin.register(Donor)
class DonorAdmin(admin.ModelAdmin):
    list_display = ('name', 'blood_group', 'district', 'upazila', 'mobile', 'age', 'available')
    list_filter = ('blood_group', 'district', 'available')
    search_fields = ('name', 'mobile')


@admin.register(BloodRequest)
class BloodRequestAdmin(admin.ModelAdmin):
    list_display = ('patient_name', 'blood_group', 'units', 'hospital', 'status', 'created_at')
    list_filter = ('status', 'blood_group')
    list_editable = ('status',)


@admin.register(BloodBank)
class BloodBankAdmin(admin.ModelAdmin):
    list_display = ('name', 'district', 'phone')


@admin.register(BloodStock)
class BloodStockAdmin(admin.ModelAdmin):
    list_display = ('bank', 'blood_group', 'units', 'expiry_date')
    list_filter = ('blood_group', 'bank')