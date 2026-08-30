from django.contrib import admin

from .models import Project, ProjectAssignment


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "name",
        "company",
        "created_at",
    )

    list_filter = ("company",)

    search_fields = (
        "name",
        "information",
    )


@admin.register(ProjectAssignment)
class ProjectAssignmentAdmin(admin.ModelAdmin):

    list_display = (
        "employee",
        "project",
        "assigned_by",
        "start_date",
        "end_date",
        "is_current",
    )

    list_filter = (
        "is_current",
        "project",
    )