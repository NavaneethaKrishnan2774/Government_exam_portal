from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import User


@admin.register(User)
class CustomUserAdmin(UserAdmin):

    model = User

    list_display = (
        "mobile",
        "name",
        "role",
        "is_staff",
        "is_superuser",
    )

    ordering = ("mobile",)

    search_fields = (
        "mobile",
        "name",
    )

    fieldsets = (
        (
            None,
            {
                "fields": (
                    "mobile",
                    "password",
                )
            },
        ),
        (
            "Personal Info",
            {
                "fields": (
                    "name",
                    "role",
                )
            },
        ),
        (
            "Permissions",
            {
                "fields": (
                    "is_active",
                    "is_staff",
                    "is_superuser",
                    "groups",
                    "user_permissions",
                )
            },
        ),
    )

    add_fieldsets = (
        (
            None,
            {
                "classes": ("wide",),
                "fields": (
                    "mobile",
                    "name",
                    "password1",
                    "password2",
                    "is_staff",
                    "is_superuser",
                ),
            },
        ),
    )