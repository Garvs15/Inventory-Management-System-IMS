from django.contrib import admin
from .models import Profile, Vendor

# Register your models here.
@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    """Admin Interface for the Profile Model."""
    list_display = ('user', 'telephone', 'email', 'role', 'status')

@admin.register(Vendor)
class VendorAdmin(admin.ModelAdmin):
    """
    Admin Interface for the Vendor Model.
    """
    fields = ('name', 'phone_number', 'address')
    list_display = ('name', 'phone_number', 'address')
    search_fields = ('name', 'phone_number', 'address')
