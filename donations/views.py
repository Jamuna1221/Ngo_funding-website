from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse
from .models import Campaign, Donation
from .forms import DonationForm
from django.db.models import Sum
from django.http import HttpResponse
import datetime

from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse
import datetime
from .models import Campaign, Donation
from .forms import DonationForm

def donate_to_campaign(request, campaign_id):
    campaign = get_object_or_404(Campaign, id=campaign_id)

    if request.method == "POST":
        form = DonationForm(request.POST)
        if form.is_valid():
            donation = form.save(commit=False)
            donation.campaign = campaign
            donation.save()

            # update collected_amount
            campaign.collected_amount += donation.amount
            campaign.save()

            # redirect to receipt page instead of auto download
            return redirect("donation_receipt", donation_id=donation.id)
    else:
        form = DonationForm()

    return render(request, "donations/donate.html", {"form": form, "campaign": campaign})


def ngo_dashboard(request, ngo_id):
    from .models import NGO  # import inside to avoid circular issues
    ngo = get_object_or_404(NGO, id=ngo_id)
    campaigns = ngo.campaigns.all()

    # Collect campaign + donor info
    dashboard_data = []
    for campaign in campaigns:
        donors = campaign.donations.all()
        total_donated = donors.aggregate(Sum("amount"))["amount__sum"] or 0
        dashboard_data.append({
            "campaign": campaign,
            "donors": donors,
            "progress": campaign.progress_percentage(),
            "total_donated": total_donated,
        })

    return render(request, "donations/dashboard.html", {
        "ngo": ngo,
        "dashboard_data": dashboard_data
    })
def reports(request):
    from .models import Campaign
    campaigns = Campaign.objects.all()

    # Separate fulfilled and active campaigns
    fulfilled = [c for c in campaigns if c.collected_amount >= c.target_amount]
    active = [c for c in campaigns if c.collected_amount < c.target_amount]

    return render(request, "donations/reports.html", {
        "fulfilled": fulfilled,
        "active": active
    })

def campaign_list(request):
    from .models import Campaign
    campaigns = Campaign.objects.all()
    return render(request, "donations/campaign_list.html", {"campaigns": campaigns})
def donation_receipt(request, donation_id):
    donation = get_object_or_404(Donation, id=donation_id)
    campaign = donation.campaign

    return render(request, "donations/receipt.html", {
        "donation": donation,
        "campaign": campaign,
    })
def download_receipt(request, donation_id):
    donation = get_object_or_404(Donation, id=donation_id)
    campaign = donation.campaign

    receipt_text = (
        f"--- Donation Receipt ---\n"
        f"Donor: {donation.donor_name}\n"
        f"Campaign: {campaign.title}\n"
        f"NGO: {campaign.ngo.name}\n"
        f"Amount Donated: {donation.amount}\n"
        f"Date: {donation.donated_on.strftime('%Y-%m-%d %H:%M:%S')}\n"
        f"Thank you for your support!"
    )

    response = HttpResponse(receipt_text, content_type="text/plain")
    filename = f"receipt_{donation.id}_{datetime.date.today()}.txt"
    response['Content-Disposition'] = f'attachment; filename="{filename}"'
    return response
