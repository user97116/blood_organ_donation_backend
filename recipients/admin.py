from .models import BloodRecipient
from django.contrib import admin
from .models import OrganRecipient
from django.db import models


class BloodRecipientAdmin(admin.ModelAdmin):
    list_display = [
        "profile",  # Display linked user object (first_name, last_name, etc.)
        "blood_type_needed",
        "donation_type",
        "request_status",
    ]
    list_filter = ["blood_type_needed", "donation_type", "request_status"]
    search_fields = [
        "profile__first_name",
        "profile__last_name",
        "donation_type",
        "blood_type_needed",
    ]

    fieldsets = (
        (
            "Recipient Info",
            {"fields": ("profile",)},  # This links to the User model
        ),
        (
            "Medical Details",
            {
                "fields": (
                    "blood_type_needed",
                    "donation_type",
                    "condition",
                    "request_status",
                )
            },
        ),
    )


class OrganRecipientAdmin(admin.ModelAdmin):
    list_display = [
        "profile",
        "organ_needed",
        "organ_donation_type",
        "urgency_level",
        "request_status",
    ]
    list_filter = [
        "organ_needed",
        "organ_donation_type",
        "urgency_level",
        "request_status",
    ]
    search_fields = ["organ_needed"]

    fieldsets = (
        (
            "Recipient Info",
            {"fields": ("profile",)},
        ),
        (
            "Medical Details",
            {
                "fields": (
                    "organ_needed",
                    "organ_donation_type",
                    "urgency_level",
                    "condition",
                    "request_status",
                )
            },
        ),
    )


admin.site.register(OrganRecipient, OrganRecipientAdmin)
admin.site.register(BloodRecipient, BloodRecipientAdmin)
