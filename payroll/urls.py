from rest_framework.routers import DefaultRouter
from .views import SalaryAdvanceViewSet

router = DefaultRouter()
router.register(r'salary-advances', SalaryAdvanceViewSet)

urlpatterns = router.urls