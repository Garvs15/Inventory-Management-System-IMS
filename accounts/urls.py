# Django core imports
from django.conf import settings
from django.conf.urls.static import static
from django.urls import path
from django.contrib.auth import views as auth_views

# LOCAL APP IMPORTS
from accounts import views as user_views
from .views import (
    ProfileListView, 
    ProfileCreateView,
    ProfileDeleteView,
    ProfileUpdateView,
    CustomerListView,
    CustomerCreateView,
    CustomerUpdateView,
    CustomerDeleteView,
    get_customers,
    VendorListView,
    VendorCreateView,
    VendorDeleteView,
    VendorUpdateView
)

urlpatterns = [
    # USER AUTHENTICATION URLs
    path('register/', user_views.register, name='user-register'),
    path('login/', auth_views.LoginView.as_view(
        template_name='accounts/login.html'), name='user-login'),
    path('profile/', user_views.profile, name='user-profile'),
    path('profile/update/', user_views.profile_update, name='user-profile-update'),
    path(
    'logout/',
    auth_views.LogoutView.as_view(template_name='accounts/logout.html'),
    name='user-logout'),

    # PROFILE URLS
    path('profiles/', ProfileListView.as_view(), name='profile_list'),
    path('new-profile/', ProfileCreateView.as_view(), name='profile-create'),
    path('profile/<int:pk>/delete/', ProfileDeleteView.as_view(), name='profile-delete'),
    path('profile/<int:pk>/update/', ProfileUpdateView.as_view(),
        name='profile-update'),

    # Customer URLS
    path('customers/', CustomerListView.as_view(), name='customer_list'),
    path('customers/create/', CustomerCreateView.as_view(), name='customer_create'),
    path('customers/<int:pk>/update/', CustomerUpdateView.as_view(), name='customer_update'),
    path('customers/<int:pk>/delete/', CustomerDeleteView.as_view(), name='customer_delete'),
    path('get_customers/', get_customers, name='get_customers'),

    # VENDOR URLS
    path('vendors/', VendorListView.as_view(), name='vendor-list'),
    path('vendors/new/', VendorCreateView.as_view(), name='vendor-create'),
    path('vendors/<int:pk>/update/', VendorUpdateView.as_view(), name='vendor-update'),
    path('vendors/<int:pk>/delete/', VendorDeleteView.as_view(), name='vendor-delete')
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)