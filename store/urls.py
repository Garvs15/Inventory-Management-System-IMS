from django.urls import path
from django.conf import settings
from django.conf.urls.static import static

# LOCAL APP IMPORTS
from . import views
from .views import (
    ProductListView,
    ProductDetailView,
    ProductCreateView,
    ProductUpdateView,
    ProductDeleteView,
    ItemSearchListView,
    DeliveryListView,
    DeliveryDetailView,
    DeliveryCreateView,
    DeliveryUpdateView,
    DeliveryDeleteView,
    get_items_ajax_view,
    CategoryListView,
    CategoryCreateView,
    CategoryDetailView,
    CategoryDeleteView,
    CategoryUpdateView
)

# URL patterns
urlpatterns = [
    # DASHBOARD
    path('', views.dashboard, name='dashboard'),

    # PRODUCT URLS
    path('products/', ProductListView.as_view(), name='productslist'),
    path('product/<slug:slug>/', ProductDetailView.as_view(), name='product-detail'),
    path('new-product/', ProductCreateView.as_view(), name='product-create'),
    path('product/<slug:slug>/update/', ProductUpdateView.as_view(), name='product-update'),
    path('product/<slug:slug>/delete/', ProductDeleteView.as_view(), name='product-delete'),

    # ITEM SEARCH
    path('search/', ItemSearchListView.as_view(), name='item_search_list_view'),

    # DELIVERY CHOICES
    path('deliveries/', DeliveryListView.as_view(), name='deliveries'),
    path('delivery/<slug:slug>/', DeliveryDetailView.as_view(), name='delivery-detail'),
    path('new-delivery/', DeliveryCreateView.as_view(), name='delivery-create'),
    path('delivery/<int:pk>/update/', DeliveryUpdateView.as_view(), name='delivery-update'),
    path('delivery/<int:pk>/delete/', DeliveryDeleteView.as_view(), name='delivery-delete'),

    # AJAX VIEW
    path('get-items/', get_items_ajax_view, name='get_items'),

    # CATEGORY URLS
    path('categories/', CategoryListView.as_view(), name='category-list'),
    path('categories/<int:pk>/', CategoryDetailView.as_view(), name='category-detail'),
    path('categories/create/', CategoryCreateView.as_view(), name='category-create'),
    path('categories/<int:pk>/update/', CategoryUpdateView.as_view(), name='category-update'),
    path('categories/<int:pk>/delete/', CategoryDeleteView.as_view(), name='category-delete')
]

# Static media files configuration for development
if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT 
    )