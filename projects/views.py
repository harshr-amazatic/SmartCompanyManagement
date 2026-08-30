from rest_framework.viewsets import ModelViewSet

from .models import Project, ProjectAssignment

from .serializers import (
    ProjectSerializer,
    ProjectAssignmentSerializer
)

from rest_framework.decorators import action
from rest_framework.response import Response



class ProjectViewSet(ModelViewSet):

    queryset = Project.objects.select_related(
        "company"
    )

    serializer_class = ProjectSerializer

    search_fields = [
        "name",
    ]

    filterset_fields = [
        "company",
    ]

    ordering_fields = [
        "name",
    ]

    ordering = [
        "name"
    ]

    @action(
    detail=True,
    methods=["get"],
    url_path="current-employees"
)
    def current_employees(self, request, pk=None):
             project = self.get_object()
         
             assignments = (
                 project.assignments
                 .filter(is_current=True)
                 .select_related("employee")
             )
         
             data = [
                 {
                     "id": assignment.employee.id,
                     "username": assignment.employee.username,
                     "name": (
                         f"{assignment.employee.first_name} "
                         f"{assignment.employee.last_name}"
                     ).strip()
                 }
                 for assignment in assignments
             ]
         
             return Response(data)

   


class ProjectAssignmentViewSet(ModelViewSet):

    queryset = ProjectAssignment.objects.select_related(
        "employee",
        "project",
        "assigned_by"
    )

    serializer_class = ProjectAssignmentSerializer