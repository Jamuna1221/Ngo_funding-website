from django import forms
from .models import Donation
from datetime import date

class DonationForm(forms.ModelForm):
    class Meta:
        model = Donation
        fields = ["donor_name", "amount"]

    def __init__(self, *args, **kwargs):
        # accept campaign in constructor
        self.campaign = kwargs.pop("campaign", None)
        super().__init__(*args, **kwargs)

    def clean_amount(self):
        amount = self.cleaned_data.get("amount")
        if amount <= 0:
            raise forms.ValidationError("Donation amount must be greater than zero.")

        # Validation for campaign rules
        if self.campaign:
            if self.campaign.deadline < date.today():
                raise forms.ValidationError("This campaign is closed (deadline passed).")
            if self.campaign.collected_amount >= self.campaign.target_amount:
                raise forms.ValidationError("This campaign has already reached its goal.")
        return amount
