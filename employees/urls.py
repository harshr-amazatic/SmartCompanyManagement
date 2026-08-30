from rest_framework.routers import DefaultRouter

from .views import (
    RoleViewSet,
    UserViewSet,
    EmploymentHistoryViewSet
)


router = DefaultRouter()

router.register(
    "roles",
    RoleViewSet,
    basename="role"
)

router.register(
    "users",
    UserViewSet,
    basename="user"
)

router.register(
    "employment-history",
    EmploymentHistoryViewSet,
    basename="employment-history"
)


urlpatterns = router.urls