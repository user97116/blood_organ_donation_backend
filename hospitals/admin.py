from django.contrib import admin
from .models import Hospital, Doctor


class HospitalAdmin(admin.ModelAdmin):
    list_display = ["name", "location", "icu_capacity", "organ_transplant_capacity"]
    search_fields = ["name", "location"]
    list_filter = ["location"]


class DoctorAdmin(admin.ModelAdmin):
    list_display = ["name", "specialization", "hospital", "availability_status"]
    search_fields = ["name", "specialization", "hospital__name"]
    list_filter = ["specialization", "availability_status"]


admin.site.register(Hospital)
admin.site.register(Doctor, DoctorAdmin)
