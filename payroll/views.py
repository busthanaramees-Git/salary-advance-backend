from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import SalaryAdvance
from .serializers import SalaryAdvanceSerializer

class SalaryAdvanceViewSet(viewsets.ModelViewSet):
    queryset = SalaryAdvance.objects.all()
    serializer_class = SalaryAdvanceSerializer
    permission_classes = [IsAuthenticated]