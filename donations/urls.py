from django.urls import path
from . import views

urlpatterns = [
    path("", views.campaign_list, name="campaign_list"),
    path("campaign/<int:campaign_id>/donate/", views.donate_to_campaign, name="donate_to_campaign"),
    path("ngo/<int:ngo_id>/dashboard/", views.ngo_dashboard, name="ngo_dashboard"),
    path("reports/", views.reports, name="reports"),
    path("receipt/<int:donation_id>/", views.donation_receipt, name="donation_receipt"),
    path("receipt/<int:donation_id>/download/", views.download_receipt, name="download_receipt"),
]
