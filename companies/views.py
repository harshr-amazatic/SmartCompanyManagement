from rest_framework.viewsets import ModelViewSet

from .models import Company
from .serializers import CompanySerializer

from employees.permissions import IsAdminOrReadOnly


class CompanyViewSet(ModelViewSet):

    queryset = Company.objects.all()

    serializer_class = CompanySerializer

    permission_classes = [
        IsAdminOrReadOnly
    ]

    