import django_filters
from .models import Sale, Purchase

class SaleFilter(django_filters.FilterSet):
    class META:
        model = Sale
        fields = ['item', 'transaction_date', 'profile']

class PurchaseFilter(django_filters.FilterSet):
    class META:
        model = Purchase
        fields = ['item', 'vendor', 'delivery_status']