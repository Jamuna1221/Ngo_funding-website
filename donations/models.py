from django.db import models

class NGO(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()

    def __str__(self):
        return self.name


class Campaign(models.Model):
    ngo = models.ForeignKey(NGO, on_delete=models.CASCADE, related_name="campaigns")
    title = models.CharField(max_length=200)
    target_amount = models.DecimalField(max_digits=10, decimal_places=2)
    collected_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    deadline = models.DateField()

    def __str__(self):
        return f"{self.title} ({self.ngo.name})"

    def progress_percentage(self):
        if self.target_amount > 0:
            return (self.collected_amount / self.target_amount) * 100
        return 0


class Donation(models.Model):
    campaign = models.ForeignKey(Campaign, on_delete=models.CASCADE, related_name="donations")
    donor_name = models.CharField(max_length=200)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    donated_on = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.donor_name} - {self.amount} for {self.campaign.title}"
