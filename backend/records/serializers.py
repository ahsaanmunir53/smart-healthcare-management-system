from rest_framework import serializers
from .models import MedicalRecord, Prescription, LabTest
from patients.serializers import PatientSerializer
from doctors.serializers import DoctorSerializer


class LabTestSerializer(serializers.ModelSerializer):
    class Meta:
        model = LabTest
        fields = ['id', 'test_name', 'ordered_date', 'test_date', 'result', 
                  'normal_range', 'is_completed']


class PrescriptionSerializer(serializers.ModelSerializer):
    frequency_display = serializers.CharField(source='get_frequency_display', read_only=True)
    
    class Meta:
        model = Prescription
        fields = ['id', 'medicine_name', 'dosage', 'frequency', 'frequency_display',
                  'duration', 'instructions']


class MedicalRecordSerializer(serializers.ModelSerializer):
    patient_name = serializers.CharField(source='patient.user.get_full_name', read_only=True)
    doctor_name = serializers.CharField(source='doctor.user.get_full_name', read_only=True)
    prescription_details = PrescriptionSerializer(many=True, read_only=True)
    lab_tests = LabTestSerializer(many=True, read_only=True)
    
    class Meta:
        model = MedicalRecord
        fields = ['id', 'patient_name', 'doctor_name', 'visit_date', 'complaint',
                  'disease_name', 'symptoms', 'diagnosis', 'prescriptions',
                  'lab_results', 'treatment_plan', 'notes', 'vital_signs',
                  'follow_up_date', 'is_resolved', 'prescription_details', 'lab_tests',
                  'created_at']
        read_only_fields = ['id', 'visit_date', 'created_at']


class MedicalRecordCreateSerializer(serializers.ModelSerializer):
    prescription_details = PrescriptionSerializer(many=True, write_only=True, required=False)
    lab_tests = LabTestSerializer(many=True, write_only=True, required=False)
    patient_id = serializers.IntegerField(write_only=True)
    
    class Meta:
        model = MedicalRecord
        fields = ['patient_id', 'complaint', 'disease_name', 'symptoms', 'diagnosis',
                  'prescriptions', 'lab_results', 'treatment_plan', 'notes', 'vital_signs',
                  'follow_up_date', 'is_resolved', 'prescription_details', 'lab_tests']
    
    def create(self, validated_data):
        prescription_data = validated_data.pop('prescription_details', [])
        lab_test_data = validated_data.pop('lab_tests', [])
        patient_id = validated_data.pop('patient_id')
        
        from patients.models import Patient
        patient = Patient.objects.get(id=patient_id)
        
        medical_record = MedicalRecord.objects.create(patient=patient, **validated_data)
        
        for prescription in prescription_data:
            Prescription.objects.create(medical_record=medical_record, **prescription)
        
        for lab_test in lab_test_data:
            LabTest.objects.create(medical_record=medical_record, **lab_test)
        
        return medical_record
