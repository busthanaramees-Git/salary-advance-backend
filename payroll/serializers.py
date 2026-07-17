from rest_framework import serializers
from .models import SalaryAdvance

class SalaryAdvanceSerializer(serializers.ModelSerializer):
    class Meta:
        model = SalaryAdvance
        fields = "__all__"