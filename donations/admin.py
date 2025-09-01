from django.contrib import admin
from .models import BloodDonation, OrganDonation


class DonationAdmin(admin.ModelAdmin):
    list_display = [
        "donor",
        "recipient",
        "donation_date",
        "amount",
        "status",
    ]
    search_fields = ["donor__profile__first_name", "recipient__profile__first_name"]
    list_filter = ["donation_date", "status"]


class OrganDonationAdmin(admin.ModelAdmin):
    list_display = ["donor", "recipient", "organ_type", "donation_date", "status"]
    search_fields = ["donor__profile__username", "recipient__profile__username"]
    list_filter = ["organ_type", "status"]


admin.site.register(OrganDonation, OrganDonationAdmin)
admin.site.register(BloodDonation, DonationAdmin)
