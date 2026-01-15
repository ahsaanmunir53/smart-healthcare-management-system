from rest_framework import serializers
from .models import Doctor, Availability
from accounts.serializers import UserSerializer


class AvailabilitySerializer(serializers.ModelSerializer):
    day_name = serializers.CharField(source='get_day_of_week_display', read_only=True)
    
    class Meta:
        model = Availability
        fields = ['id', 'day_of_week', 'day_name', 'start_time', 'end_time', 'is_available']


class DoctorSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    hospital_name = serializers.StringRelatedField(source='hospital', read_only=True)
    department_name = serializers.StringRelatedField(source='department', read_only=True)
    availabilities = AvailabilitySerializer(many=True, read_only=True)
    
    class Meta:
        model = Doctor
        fields = ['id', 'user', 'hospital_name', 'department_name', 'specialization',
                  'license_number', 'years_of_experience', 'education', 'bio', 'gender',
                  'is_available', 'consultation_fee', 'working_hours_start', 'working_hours_end',
                  'rating', 'total_consultations', 'availabilities', 'created_at']
        read_only_fields = ['id', 'rating', 'total_consultations', 'created_at']


class DoctorRegistrationSerializer(serializers.ModelSerializer):
    user_id = serializers.IntegerField(write_only=True)
    hospital_id = serializers.IntegerField(write_only=True)
    
    class Meta:
        model = Doctor
        fields = ['user_id', 'hospital_id', 'specialization', 'license_number',
                  'years_of_experience', 'education', 'bio', 'gender', 'date_of_birth',
                  'consultation_fee', 'working_hours_start', 'working_hours_end']
    
    def create(self, validated_data):
        user_id = validated_data.pop('user_id')
        hospital_id = validated_data.pop('hospital_id')
        
        from accounts.models import User
        from hospitals.models import Hospital
        
        user = User.objects.get(id=user_id, role='DOCTOR')
        hospital = Hospital.objects.get(id=hospital_id)
        
        doctor = Doctor.objects.create(user=user, hospital=hospital, **validated_data)
        return doctor


class DoctorUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Doctor
        fields = ['specialization', 'education', 'bio', 'is_available',
                  'consultation_fee', 'working_hours_start', 'working_hours_end']
