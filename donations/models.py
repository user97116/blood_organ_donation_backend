from django.conf import settings
from django.db import models
from users.models import Donor
from recipients.models import BloodRecipient, OrganRecipient


class DonationStatus(models.TextChoices):
    PENDING = "Pending", "Pending"
    COMPLETED = "Completed", "Completed"
    CANCELLED = "Cancelled", "Cancelled"


class BloodDonation(models.Model):
    donor = models.ForeignKey(Donor, on_delete=models.CASCADE)
    recipient = models.ForeignKey(
        "recipients.BloodRecipient", on_delete=models.CASCADE, related_name="donations"
    )
    donation_date = models.DateField(auto_now_add=True)
    amount = models.FloatField()  # Amount of blood donated
    status = models.CharField(
        max_length=10, choices=DonationStatus.choices, default=DonationStatus.PENDING
    )

    def __str__(self):
        return f"Donation from {self.donor.profile.first_name} to {self.recipient.profile.first_name}"


class OrganType(models.TextChoices):
    KIDNEY = "Kidney", "Kidney"
    LIVER = "Liver", "Liver"
    HEART = "Heart", "Heart"
    LUNG = "Lung", "Lung"
    PANCREAS = "Pancreas", "Pancreas"


class OrganDonation(models.Model):
    donor = models.ForeignKey(Donor, on_delete=models.CASCADE)
    recipient = models.ForeignKey(OrganRecipient, on_delete=models.CASCADE)
    organ_type = models.CharField(max_length=50, choices=OrganType.choices)
    donation_date = models.DateField(auto_now_add=True)
    status = models.CharField(
        max_length=10, choices=DonationStatus.choices, default=DonationStatus.PENDING
    )

    def __str__(self):
        return (
            f"Organ Donation from {self.donor} to {self.recipient} ({self.organ_type})"
        )
