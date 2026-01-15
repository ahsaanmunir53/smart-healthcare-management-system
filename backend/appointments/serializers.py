from rest_framework import serializers
from .models import Appointment, AppointmentSlot, AppointmentRating
from django.utils import timezone


class AppointmentSlotSerializer(serializers.ModelSerializer):
    class Meta:
        model = AppointmentSlot
        fields = ['id', 'date', 'start_time', 'end_time', 'is_available',
                  'max_appointments', 'current_appointments']


class AppointmentRatingSerializer(serializers.ModelSerializer):
    class Meta:
        model = AppointmentRating
        fields = ['id', 'rating', 'comment', 'created_at']
        read_only_fields = ['id', 'created_at']


class AppointmentSerializer(serializers.ModelSerializer):
    patient_name = serializers.CharField(source='patient.user.get_full_name', read_only=True)
    doctor_name = serializers.CharField(source='doctor.user.get_full_name', read_only=True)
    hospital_name = serializers.CharField(source='hospital.name', read_only=True)
    rating = AppointmentRatingSerializer(read_only=True)
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    type_display = serializers.CharField(source='get_appointment_type_display', read_only=True)
    
    class Meta:
        model = Appointment
        fields = ['id', 'patient_name', 'doctor_name', 'hospital_name', 'appointment_date',
                  'appointment_type', 'type_display', 'reason_for_visit', 'status', 'status_display',
                  'notes_from_doctor', 'diagnosis_code', 'fee', 'is_paid', 'payment_method',
                  'is_upcoming', 'rating', 'created_at']
        read_only_fields = ['id', 'created_at', 'is_upcoming']


class AppointmentCreateSerializer(serializers.ModelSerializer):
    doctor_id = serializers.IntegerField(write_only=True)
    
    class Meta:
        model = Appointment
        fields = ['doctor_id', 'appointment_date', 'appointment_type', 'reason_for_visit']
    
    def validate_appointment_date(self, value):
        if value <= timezone.now():
            raise serializers.ValidationError("Appointment date must be in the future")
        return value
    
    def create(self, validated_data):
        doctor_id = validated_data.pop('doctor_id')
        from doctors.models import Doctor
        doctor = Doctor.objects.get(id=doctor_id)
        
        appointment = Appointment.objects.create(
            doctor=doctor,
            hospital=doctor.hospital,
            **validated_data
        )
        return appointment


class AppointmentUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Appointment
        fields = ['appointment_date', 'appointment_type', 'reason_for_visit', 'status',
                  'notes_from_doctor', 'diagnosis_code', 'is_paid', 'payment_method']
    
    def validate_appointment_date(self, value):
        if value <= timezone.now():
            raise serializers.ValidationError("Appointment date must be in the future")
        return value
