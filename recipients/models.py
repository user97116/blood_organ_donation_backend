from django.db import models
from django.conf import settings
from users.models import Profile


class OrganDonationType(models.TextChoices):
    LIVING = "living", "Living Donation"
    DECEASED_BRAIN_DEATH = "deceased_brain", "Deceased (Brain Death)"
    DECEASED_CIRCULATORY = "deceased_circulatory", "Deceased (Circulatory Death)"


class OrganRecipient(models.Model):
    ORGAN_CHOICES = [
        ("kidney", "Kidney"),
        ("liver", "Liver"),
        ("heart", "Heart"),
        ("lung", "Lung"),
        ("pancreas", "Pancreas"),
        ("intestine", "Intestine"),
    ]

    class UrgencyLevel(models.TextChoices):
        HIGH = "High", "High"
        MEDIUM = "Medium", "Medium"
        LOW = "Low", "Low"

    profile = models.OneToOneField(
        Profile,
        on_delete=models.CASCADE,
        related_name="organ_recipient_profile",
    )
    organ_needed = models.CharField(max_length=20, choices=ORGAN_CHOICES)
    organ_donation_type = models.CharField(
        max_length=20, choices=OrganDonationType.choices
    )
    urgency_level = models.CharField(
        max_length=10, choices=UrgencyLevel.choices, default=UrgencyLevel.MEDIUM
    )  # Using UrgencyLevel Enum
    condition = models.TextField()
    request_status = models.BooleanField(default=True)

    def __str__(self):
        return (
            f"{self.profile.first_name} {self.profile.last_name} ({self.organ_needed})"
        )


class BloodType(models.TextChoices):
    A_POS = "A+", "A +"
    A_NEG = "A-", "A -"
    B_POS = "B+", "B +"
    B_NEG = "B-", "B -"
    AB_POS = "AB+", "AB +"
    AB_NEG = "AB-", "AB -"
    O_POS = "O+", "O +"
    O_NEG = "O-", "O -"


class DonationType(models.TextChoices):
    WHOLE_BLOOD = "whole_blood", "Whole Blood"
    PLATELET = "platelet", "Platelet"
    PLASMA = "plasma", "Plasma"
    DOUBLE_RED = "double_red", "Double Red Cells"


class BloodRecipient(models.Model):
    profile = models.OneToOneField(
        Profile,
        on_delete=models.CASCADE,
        related_name="recipient_profile",
    )
    blood_type_needed = models.CharField(
        max_length=3,
        choices=BloodType.choices,
    )
    donation_type = models.CharField(max_length=20, choices=DonationType.choices)
    condition = models.TextField()  # Condition describing why blood is needed
    request_status = models.BooleanField(
        default=False
    )  # True if the request is open, False if fulfilled

    def __str__(self):
        return f"{self.profile.first_name} {self.profile.last_name} ({self.blood_type_needed})"
