
from .models import Employees
from rest_framework import serializers
class EmpSerializer(serializers.ModelSerializer):
    class Meta:
        model=Employees
        fields="__all__"
