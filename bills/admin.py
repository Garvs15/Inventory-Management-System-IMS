from django.contrib import admin
from .models import Bill

# Register your models here.
@admin.register(Bill)
class BillAdmin(admin.ModelAdmin):
    """Admin interface for managing Bill Interface."""

    fields = (
        'date',
        'institution_name',
        'phone_number',
        'email',
        'address',
        'description',
        'payment_details',
        'amount',
        'status'
    )

    list_display = (
        'slug',
        'date',
        'institution_name',
        'phone_number',
        'email',
        'address',
        'description',
        'payment_details',
        'amount',
        'status'
    )