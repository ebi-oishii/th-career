from django.urls import path

from . import views

app_name = "careers"

urlpatterns = [
    path('create_career/', views.CreateCareerView.as_view(), name="create_career"),
    path('create_company/', views.CreateCompanyView.as_view(), name="create_company"),
]
