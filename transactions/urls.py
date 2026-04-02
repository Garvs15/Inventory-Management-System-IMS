# DJANGO CORE IMPORTS

from django.urls import path
from django.conf import settings
from django.conf.urls.static import static

# LOCAL APP IMPORTS
from .views import (
    SaleListView,
    SaleDetailView,
    SaleCreateView,
    SaleDeleteView,
    PurchaseListView,
    PurchaseCreateView,
    PurchaseDetailView,
    PurchaseUpdateView,
    PurchaseDeleteView,

    export_sales_to_excel,
    export_purchases_to_excel
)

# URL PATTERNS
urlpatterns = [
    # SALE URLS
    path('sales/', SaleListView.as_view(), name='saleslist'),
    path('sale/<int:pk>/', SaleDetailView.as_view(), name='sale-detail'),
    path('new-sale/', SaleCreateView, name='sale-create'),
    path('sale/<slug:slug>/delete/', SaleDeleteView.as_view(), name='sale-delete'),

    # SALES AND PURCHASES EXPORT
    path('sales/export/', export_sales_to_excel, name='sales-export'),
    path('purchases/export/', export_purchases_to_excel, name='purchases-export'),

    # PURCHASE URLS
    path('purchases/', PurchaseListView.as_view(), name='purchaseslist'),
    path('purchase/<slug:slug>/', PurchaseDetailView.as_view(), name='purchase-detail'),
    path('new-purchase/', PurchaseCreateView.as_view(), name='purchase-create'),
    path('purchase/<int:pk>/update/', PurchaseUpdateView.as_view(), name='purchase-update'),
    path('purchase/<int:pk>/delete/', PurchaseDeleteView.as_view(), name='purchase-delete')
]

# STATIC MEDIA FILES CONFIGURATION FOR DEVELOPMENT
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

