from rest_framework.viewsets import ModelViewSet

from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .permissions import IsAdminOrReadOnly, IsOwnerOrAdmin
from .filters import UserFilter
from .pagination import StandardResultsPagination

from .models import (
    Role,
    User,
    EmploymentHistory
)

from .serializers import (
    RoleSerializer,
    SimpleUserSerializer,
    UserSerializer,
    EmploymentHistorySerializer,
    EmployeeDetailsSerializer,
)


class RoleViewSet(ModelViewSet):

    queryset = Role.objects.all()

    serializer_class = RoleSerializer


class UserViewSet(ModelViewSet):

    queryset = User.objects.all()

    serializer_class = UserSerializer

    pagination_class = (
        StandardResultsPagination
    )

    permission_classes = [
        IsAuthenticated,
        IsOwnerOrAdmin
    ]

    search_fields = [
            "username",
            "first_name",
            "last_name",
    ]

    filterset_class = UserFilter

    ordering_fields = [
        "username",
        "first_name",
        "last_name",
        "date_joined",
    ]

    @action(
        detail=True,
        methods=["get"]
    )
    def details(self, request, pk=None):

        employee = self.get_object()

        serializer = EmployeeDetailsSerializer(
            employee
        )

        return Response(serializer.data)

    @action(
    detail=False,
    methods=["get"],
    url_path="current-employees"
)
    def current_employees(self, request):

        users = User.objects.filter(
               employment_history__is_current=True
           ).distinct()
       
        serializer = SimpleUserSerializer(
               users,
               many=True
           )
       
        return Response(serializer.data)


    @action(
    detail=False,
    methods=["get"],
    url_path="me"
)
    def me(self, request):
            serializer = SimpleUserSerializer(
                request.user
            )
        
            return Response(
                serializer.data
            )

      

    


class EmploymentHistoryViewSet(ModelViewSet):

    queryset = EmploymentHistory.objects.select_related(
        "employee",
        "company",
        "role"
    )

    serializer_class = EmploymentHistorySerializer