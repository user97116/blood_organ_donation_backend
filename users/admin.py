from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser
from .models import Donor, Profile


class CustomUserAdmin(UserAdmin):
    model = CustomUser
    list_display = ["username", "email", "user_type"]
    list_filter = ["user_type"]
    fieldsets = (
        (None, {"fields": ("username", "password")}),
        ("User Info", {"fields": ("email", "user_type")}),
    )
    add_fieldsets = (
        (
            None,
            {
                "classes": ("wide",),
                "fields": ("username", "email", "password1", "password2", "user_type"),
            },
        ),
    )
    search_fields = ("username", "email")
    ordering = ("username",)
    filter_horizontal = ()


class DonorAdmin(admin.ModelAdmin):
    # Add 'user' to the list of fields displayed in the donor list
    list_display = [
        "profile",  # Display the associated user
        "blood_type",
        "organs_willing_to_donate",
        "is_eligible",
        "is_verified",
    ]
    list_filter = [
        "blood_type",
        "organs_willing_to_donate",
        "is_eligible",
        "is_verified",
    ]
    search_fields = [
        "blood_type",
        "profile__username",
    ]

    fieldsets = (
        (
            None,
            {
                "fields": (
                    "profile",  # Add user to the form view
                    "blood_type",
                    "organs_willing_to_donate",
                    "is_eligible",
                    "is_verified",
                )
            },
        ),
    )

    # If you want to filter based on the user in the admin panel, you can use 'user' as part of 'list_filter'
    list_filter = [
        "blood_type",
        "organs_willing_to_donate",
        "is_eligible",
        "is_verified",
        "profile",
    ]

    # Optionally, use the 'user__username' in search_fields to search by the username of the associated user.
    search_fields = [
        "blood_type",
        "profile__username",
    ]


class ProfileAdmin(admin.ModelAdmin):
    list_display = ("first_name", "last_name", "user", "age", "city", "state")
    search_fields = ("first_name", "last_name", "user__username", "city", "state")
    list_filter = ("city", "state")


admin.site.register(CustomUser, CustomUserAdmin)
admin.site.register(Donor, DonorAdmin)
admin.site.register(Profile, ProfileAdmin)
