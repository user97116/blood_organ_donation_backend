from django.contrib import admin
from .models import TestType, MedicalTest, MedicalReport, TestRequest


class TestTypeAdmin(admin.ModelAdmin):
    list_display = ["name", "description"]
    search_fields = ["name"]


class MedicalTestAdmin(admin.ModelAdmin):
    list_display = [
        "profile",
        "test_type",
        "date_taken",
        "conducted_by",
        "result_summary",
    ]
    list_filter = ["test_type", "date_taken"]
    search_fields = ["profile__first_name", "profile__last_name", "test_type__name"]


class MedicalReportAdmin(admin.ModelAdmin):
    list_display = ["test", "findings"]
    search_fields = ["test__profile__first_name", "test__test_type__name", "findings"]


class TestRequestAdmin(admin.ModelAdmin):
    list_display = ["test_type", "profile", "requested_by", "requested_at", "status"]
    list_filter = ["status", "test_type", "requested_at"]
    search_fields = ["profile__first_name", "requested_by__user__username"]


# Registering all models with admin
admin.site.register(TestType, TestTypeAdmin)
admin.site.register(MedicalTest, MedicalTestAdmin)
admin.site.register(MedicalReport, MedicalReportAdmin)
admin.site.register(TestRequest, TestRequestAdmin)
