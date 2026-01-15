from rest_framework import serializers
from .models import Patient, Doctor, Appointment, MedicalData
from django.contrib.auth import get_user_model

User = get_user_model()

class PatientSerializer(serializers.ModelSerializer):
    user = serializers.PrimaryKeyRelatedField(queryset=User.objects.all())

    class Meta:
        model = Patient
        fields = ['id', 'user', 'age', 'gender', 'blood_group', 'medical_history']

class DoctorSerializer(serializers.ModelSerializer):
    user = serializers.PrimaryKeyRelatedField(queryset=User.objects.all())

    class Meta:
        model = Doctor
        fields = ['id', 'user', 'specialization', 'availability', 'is_active']

class AppointmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Appointment
        fields = ['id', 'patient', 'doctor', 'date', 'status']

class MedicalDataSerializer(serializers.ModelSerializer):
    class Meta:
        model = MedicalData
        fields = ['id', 'patient', 'symptoms', 'lab_results', 'diagnosis', 'created_at']