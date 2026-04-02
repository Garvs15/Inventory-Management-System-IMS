from django.shortcuts import render
from django.urls import reverse

# CLASS BASED VIEWS
from django.views.generic import (
    CreateView,
    UpdateView,
    DeleteView
)

# THIRD PARTY PACKAGES
from django_tables2 import SingleTableView
from django_tables2.export.views import ExportMixin

# AUTHENTICATION AND PERMISSIONs
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin

# Create your views here.
class BillListView(LoginRequiredMixin, ExportMixin, SingleTableView):
    """"""
