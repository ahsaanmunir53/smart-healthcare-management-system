from rest_framework import serializers
from .models import Patient
from accounts.serializers import UserSerializer


class PatientSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    bmi = serializers.SerializerMethodField()
    
    class Meta:
        model = Patient
        fields = ['id', 'user', 'age', 'gender', 'blood_group', 'height', 'weight',
                  'address', 'city', 'state', 'postal_code', 'emergency_contact_name',
                  'emergency_contact_number', 'emergency_contact_relation', 'medical_history',
                  'allergies', 'current_medications', 'insurance_provider', 'insurance_number',
                  'bmi', 'created_at']
        read_only_fields = ['id', 'created_at']
    
    def get_bmi(self, obj):
        if obj.height and obj.weight:
            height_m = obj.height / 100
            return round(obj.weight / (height_m ** 2), 2)
        return None


class PatientRegistrationSerializer(serializers.ModelSerializer):
    user_id = serializers.IntegerField(write_only=True)
    
    class Meta:
        model = Patient
        fields = ['user_id', 'age', 'gender', 'blood_group', 'height', 'weight',
                  'address', 'city', 'state', 'postal_code', 'emergency_contact_name',
                  'emergency_contact_number', 'emergency_contact_relation', 'medical_history',
                  'allergies', 'current_medications', 'insurance_provider', 'insurance_number']
    
    def create(self, validated_data):
        user_id = validated_data.pop('user_id')
        from accounts.models import User
        user = User.objects.get(id=user_id, role='PATIENT')
        patient = Patient.objects.create(user=user, **validated_data)
        return patient


class PatientUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Patient
        fields = ['age', 'blood_group', 'height', 'weight', 'address', 'city', 'state',
                  'postal_code', 'emergency_contact_name', 'emergency_contact_number',
                  'emergency_contact_relation', 'medical_history', 'allergies',
                  'current_medications', 'insurance_provider', 'insurance_number']
