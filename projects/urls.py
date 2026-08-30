from rest_framework.routers import DefaultRouter

from .views import (
    ProjectViewSet,
    ProjectAssignmentViewSet
)


router = DefaultRouter()

router.register(
    "projects",
    ProjectViewSet,
    basename="project"
)

router.register(
    "project-assignments",
    ProjectAssignmentViewSet,
    basename="project-assignment"
)

urlpatterns = router.urls