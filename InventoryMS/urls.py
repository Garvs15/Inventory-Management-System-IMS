from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

import accounts

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('accounts.urls')),
    path('', include('store.urls')),
    path('transactions/', include('transactions.urls')),
    path('invoice/', include('invoice.urls')),
    # path('bills/', include('bills.urls'))
]

# ✅ ADD THIS
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)