from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import User, Role, EmploymentHistory


@admin.register(User)
class CustomUserAdmin(UserAdmin):

    list_display = (
        "username",
        "first_name",
        "last_name",
        "mobile_number",
        "gender",
        "is_staff",
    )

    fieldsets = UserAdmin.fieldsets + (
        (
            "Employee Information",
            {
                "fields": (
                    "mobile_number",
                    "gender",
                    "qualification",
                )
            },
        ),
    )

    add_fieldsets = UserAdmin.add_fieldsets + (
        (
            "Employee Information",
            {
                "fields": (
                    "first_name",
                    "last_name",
                    "mobile_number",
                    "gender",
                    "qualification",
                )
            },
        ),
    )


@admin.register(Role)
class RoleAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "name",
        "created_at",
    )

    search_fields = ("name",)


@admin.register(EmploymentHistory)
class EmploymentHistoryAdmin(admin.ModelAdmin):

    list_display = (
        "employee",
        "company",
        "role",
        "joining_date",
        "leaving_date",
        "is_current",
    )

    list_filter = (
        "is_current",
        "company",
        "role",
    )

    search_fields = (
        "employee__username",
        "employee__first_name",
        "employee__last_name",
    )