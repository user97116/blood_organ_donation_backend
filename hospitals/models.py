from django.db import models
from django.conf import settings


class Specialization(models.TextChoices):
    CARDIOLOGIST = "Cardiologist", "Cardiologist"
    NEUROLOGIST = "Neurologist", "Neurologist"
    ORTHOPEDIST = "Orthopedist", "Orthopedist"
    GENERAL_SURGEON = "General Surgeon", "General Surgeon"
    PEDIATRICIAN = "Pediatrician", "Pediatrician"
    GYNECOLOGIST = "Gynecologist", "Gynecologist"


class Doctor(models.Model):
    name = models.CharField(max_length=255)
    specialization = models.CharField(max_length=50, choices=Specialization.choices)
    hospital = models.ForeignKey("Hospital", on_delete=models.CASCADE)
    contact_info = models.CharField(max_length=10, blank=True, null=True)
    availability_status = models.BooleanField(
        default=True
    )  # Whether the doctor is available for consultations

    def __str__(self):
        return f"Dr. {self.name} - {self.specialization} at {self.hospital.name}"

    class Meta:
        verbose_name = "Doctor"
        verbose_name_plural = "Doctors"


class Hospital(models.Model):
    name = models.CharField(max_length=255)
    location = models.CharField(max_length=255)
    contact_number = models.CharField(max_length=10)
    email = models.EmailField()
    icu_capacity = models.PositiveIntegerField()  # Total ICU beds
    icu_occupied = models.PositiveIntegerField(default=0)  # Occupied ICU beds
    organ_transplant_capacity = models.PositiveIntegerField()  # Per year
    available_blood_units = models.PositiveIntegerField(
        default=0
    )  # Optional - units in blood bank
    has_transplant_unit = models.BooleanField(default=True)
    is_active = models.BooleanField(
        default=True
    )  # For soft-deletion or visibility control

    def __str__(self):
        return f"{self.name} ({self.location})"

    class Meta:
        verbose_name = "Hospital"
        verbose_name_plural = "Hospitals"
