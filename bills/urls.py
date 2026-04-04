from django.urls import path

# LOCAL APP IMPORTS
from .views import (
    BillDeleteView,
    BillListView,
    BillCreateView,
    BillUpdateView
)

# URL Patterns
urlpatterns = [
    # BILL URLS
    path('bills/', BillListView.as_view(), name='bill_list'),
    path('new-bill/', BillCreateView.as_view(), name='bill_create'),
    path('bill/<slug:slug>/update/', BillUpdateView.as_view(), name='bill_update'),
    path('bill/<int:pk>/delete/', BillDeleteView.as_view(), name='bill_delete')
]
