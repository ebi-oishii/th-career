from django.urls import path

from . import views
from .views import company_detail_view

app_name = "companies"

urlpatterns = [
    path('create_company/', views.CreateCompanyView.as_view(), name="create_company"),
    path('company_detail/<uuid:company_id>/', company_detail_view, name="company_detail"),
]
