from django.conf import settings
from django.db import models
from companies.models import Company
from django.core.exceptions import ValidationError


class Project(models.Model):

    name = models.CharField(
        max_length=255
    )

    information = models.TextField()

    company = models.ForeignKey(
        Company,
        on_delete=models.CASCADE,
        related_name="projects"
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return self.name




class ProjectAssignment(models.Model):

    employee = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="project_assignments"
    )

    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name="assignments"
    )

    assigned_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        related_name="assignments_created",
        null=True,
        blank=True
    )

    start_date = models.DateField()

    end_date = models.DateField(
        blank=True,
        null=True
    )

    is_current = models.BooleanField(
        default=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )


    def clean(self):
            if self.end_date and self.end_date < self.start_date:
                raise ValidationError(
                    "End date cannot be before start date."
                )
        
            if self.is_current and self.end_date:
                raise ValidationError(
                    "Current project assignment cannot have an end date."
                )
        
            if not self.is_current and not self.end_date:
                raise ValidationError(
                    "Previous project assignment must have an end date."
                )
    

    def __str__(self):
        status = "Current" if self.is_current else "Previous"
        return f"{self.employee} → {self.project} ({status})"    