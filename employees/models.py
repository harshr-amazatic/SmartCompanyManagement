from django.contrib.auth.models import AbstractUser
from django.db import models
from companies.models import Company
from django.db.models import Q
from django.core.exceptions import ValidationError

class User(AbstractUser):

    class GenderChoices(models.TextChoices):
        MALE = "M", "Male"
        FEMALE = "F", "Female"
        OTHER = "O", "Other"

    mobile_number = models.CharField(
        max_length=15,
        unique=True
    )

    gender = models.CharField(
        max_length=1,
        choices=GenderChoices.choices
    )

    qualification = models.CharField(
        max_length=255,
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Role(models.Model):

    name = models.CharField(
        max_length=100,
        unique=True
    )

    description = models.TextField(
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return self.name



class EmploymentHistory(models.Model):

    employee = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="employment_history"
    )

    company = models.ForeignKey(
        Company,
        on_delete=models.CASCADE,
        related_name="employee_history"
    )

    role = models.ForeignKey(
        Role,
        on_delete=models.PROTECT,
        related_name="employee_history"
    )

    joining_date = models.DateField()

    leaving_date = models.DateField(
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

    class Meta:
      constraints = [
        models.UniqueConstraint(
            fields=["employee"],
            condition=Q(is_current=True),
            name="unique_current_employment_per_employee"
        )
    ]


    def clean(self):
       if self.leaving_date and self.leaving_date < self.joining_date:
          raise ValidationError(
            "Leaving date cannot be before joining date."
        )

       if self.is_current and self.leaving_date:
          raise ValidationError(
            "Current employment cannot have a leaving date."
        )

       if not self.is_current and not self.leaving_date:
          raise ValidationError(
            "Previous employment must have a leaving date."
        )  

    def __str__(self):
        return (
            f"{self.employee} - "
            f"{self.company} - "
            f"{self.role}"
        )


class ActivityLog(models.Model):

    message = models.CharField(
        max_length=255
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.message
    
