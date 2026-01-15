from rest_framework import serializers
from .models import Hospital, Department


class DepartmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Department
        fields = ['id', 'name', 'description', 'head_of_department', 'contact_number']


class HospitalSerializer(serializers.ModelSerializer):
    departments = DepartmentSerializer(many=True, read_only=True)
    created_by_email = serializers.StringRelatedField(source='created_by', read_only=True)
    
    class Meta:
        model = Hospital
        fields = ['id', 'name', 'address', 'city', 'state', 'postal_code', 'contact_number',
                  'email', 'license_number', 'website', 'created_by_email', 'is_verified',
                  'is_active', 'total_beds', 'department_count', 'departments', 'created_at']
        read_only_fields = ['id', 'created_at', 'created_by_email']


class HospitalCreateUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Hospital
        fields = ['name', 'address', 'city', 'state', 'postal_code', 'contact_number',
                  'email', 'license_number', 'registration_certificate', 'website', 'total_beds']
    
    def validate_license_number(self, value):
        if Hospital.objects.filter(license_number=value).exclude(pk=self.instance.pk if self.instance else None).exists():
            raise serializers.ValidationError("License number already exists")
        return value


class DepartmentCreateUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Department
        fields = ['name', 'description', 'head_of_department', 'contact_number']
