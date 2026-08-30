import django_filters

from .models import User


class UserFilter(
    django_filters.FilterSet
):

    company = django_filters.NumberFilter(
        method="filter_by_company"
    )

    is_current = django_filters.BooleanFilter(
        method="filter_by_current_status"
    )

    def filter_by_company(
        self,
        queryset,
        name,
        value
    ):

        return queryset.filter(
            employment_history__company_id=value,
            employment_history__is_current=True,
        ).distinct()

    def filter_by_current_status(
        self,
        queryset,
        name,
        value
    ):

        return queryset.filter(
            employment_history__is_current=value
        ).distinct()

    class Meta:

        model = User

        fields = [
            "gender",
            "qualification",
        ]