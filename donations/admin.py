from django.contrib import admin
from .models import NGO, Campaign, Donation

@admin.register(NGO)
class NGOAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "description")

@admin.register(Campaign)
class CampaignAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "ngo", "target_amount", "collected_amount", "deadline")
    list_filter = ("ngo", "deadline")

@admin.register(Donation)
class DonationAdmin(admin.ModelAdmin):
    list_display = ("id", "donor_name", "campaign", "amount", "donated_on")
    list_filter = ("campaign",)
