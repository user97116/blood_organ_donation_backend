from django.contrib.auth.models import AbstractUser
from django.db import models
from django.conf import settings

USER_TYPES = [
    ("donor", "Donor"),
    ("recipient", "Recipient"),
    ("hospital", "Hospital"),
    ("admin", "Admin"),
]


class CustomUser(AbstractUser):
    user_type = models.CharField(max_length=10, choices=USER_TYPES, default="recipient")
    email = models.EmailField(unique=True, blank=False, null=False)

    def __str__(self):
        return f"{self.username} ({self.user_type})"

    class Meta:
        verbose_name = "User"
        verbose_name_plural = "Users"


class Profile(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
    )
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    age = models.PositiveIntegerField()
    gender = models.CharField(
        max_length=10, choices=[("male", "Male"), ("female", "Female")]
    )
    weight = models.DecimalField(max_digits=5, decimal_places=2)
    height = models.DecimalField(max_digits=5, decimal_places=2)
    address = models.TextField()
    phone_number = models.CharField(max_length=15)
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.user.username} ({self.user.user_type})"


class BloodType(models.TextChoices):
    A_POS = "A+", "A +"
    A_NEG = "A-", "A -"
    B_POS = "B+", "B +"
    B_NEG = "B-", "B -"
    AB_POS = "AB+", "AB +"
    AB_NEG = "AB-", "AB -"
    O_POS = "O+", "O +"
    O_NEG = "O-", "O -"


ORGAN_CHOICES = [
    ("None", "None"),
    ("kidney", "Kidney"),
    ("liver", "Liver"),
    ("heart", "Heart"),
    ("lung", "Lung"),
    ("pancreas", "Pancreas"),
    ("intestine", "Intestine"),
]


class Donor(models.Model):
    profile = models.OneToOneField(
        Profile, on_delete=models.CASCADE, related_name="donor_profile"
    )
    blood_type = models.CharField(
        max_length=3, choices=BloodType.choices, default=BloodType.O_POS
    )
    organs_willing_to_donate = models.CharField(
        max_length=20, choices=ORGAN_CHOICES, default=ORGAN_CHOICES[0]
    )
    is_eligible = models.BooleanField(default=True)
    is_verified = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.profile.first_name} {self.profile.last_name} ({self.blood_type})"
