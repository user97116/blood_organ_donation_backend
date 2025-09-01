from django.db import models

from hospitals.models import Doctor
from users.models import Profile


class TestType(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name


class MedicalTest(models.Model):
    profile = models.ForeignKey(Profile, on_delete=models.CASCADE)
    test_type = models.ForeignKey(TestType, on_delete=models.CASCADE)
    date_taken = models.DateField(auto_now_add=True)
    conducted_by = models.ForeignKey(
        Doctor, on_delete=models.SET_NULL, null=True, blank=True
    )
    result_summary = models.TextField(blank=True, null=True)

    def __str__(self):
        return (
            f"{self.test_type.name} for {self.profile.first_name} on {self.date_taken}"
        )


class MedicalReport(models.Model):
    test = models.OneToOneField(
        MedicalTest, on_delete=models.CASCADE, related_name="report"
    )
    document = models.FileField(upload_to="medical_reports/")
    findings = models.TextField()
    recommendation = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"Report for {self.test}"


class TestRequest(models.Model):
    requested_by = models.ForeignKey(Doctor, on_delete=models.CASCADE)
    profile = models.ForeignKey(Profile, on_delete=models.CASCADE)
    test_type = models.ForeignKey(TestType, on_delete=models.CASCADE)
    requested_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(
        max_length=20,
        choices=[
            ("pending", "Pending"),
            ("completed", "Completed"),
            ("cancelled", "Cancelled"),
        ],
        default="pending",
    )
    note = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.test_type.name} for {self.profile.first_name} - {self.status}"
