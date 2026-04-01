import django_tables2 as tables
from django.shortcuts import render

from .models import Profile

class ProfileTable(tables.Table):
    """Table representation for Profile Model."""

    class Meta:
        """Meta options for the ProfileTable."""
        model = Profile
        template_name = "django_tables2/semantic.html"
        field = (
            'date',
            'customer_name',
            'contact_number',
            'item',
            'price_per_item',
            'quantity',
            'total'
        )
        order_by_field = 'sort'
