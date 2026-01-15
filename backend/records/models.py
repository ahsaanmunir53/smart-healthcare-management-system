from django.db import models
from doctors.models import Doctor
from patients.models import Patient


class MedicalRecord(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='medical_records')
    doctor = models.ForeignKey(Doctor, on_delete=models.SET_NULL, null=True,
                              related_name='medical_records')
    visit_date = models.DateTimeField(auto_now_add=True)
    complaint = models.TextField()
    disease_name = models.CharField(max_length=255)
    symptoms = models.TextField()
    diagnosis = models.TextField()
    prescriptions = models.TextField()
    lab_results = models.TextField(blank=True)
    treatment_plan = models.TextField(blank=True)
    notes = models.TextField(blank=True)
    vital_signs = models.JSONField(default=dict, blank=True)  # BP, HR, Temp, etc.
    follow_up_date = models.DateField(null=True, blank=True)
    is_resolved = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'records_medicalrecord'
        ordering = ['-visit_date']
        indexes = [
            models.Index(fields=['patient', '-visit_date']),
            models.Index(fields=['doctor', '-visit_date']),
        ]
    
    def __str__(self):
        return f"{self.patient.user.email} - {self.disease_name} ({self.visit_date.date()})"


class Prescription(models.Model):
    FREQUENCY_CHOICES = [
        ('OD', 'Once Daily'),
        ('BD', 'Twice Daily'),
        ('TDS', 'Thrice Daily'),
        ('QID', 'Four Times Daily'),
        ('SOS', 'As Needed'),
    ]
    
    medical_record = models.ForeignKey(MedicalRecord, on_delete=models.CASCADE,
                                      related_name='prescription_details')
    medicine_name = models.CharField(max_length=255)
    dosage = models.CharField(max_length=100)
    frequency = models.CharField(max_length=10, choices=FREQUENCY_CHOICES)
    duration = models.CharField(max_length=100)  # e.g., "7 days"
    instructions = models.TextField(blank=True)
    
    class Meta:
        db_table = 'records_prescription'
    
    def __str__(self):
        return f"{self.medicine_name} - {self.dosage}"


class LabTest(models.Model):
    medical_record = models.ForeignKey(MedicalRecord, on_delete=models.CASCADE,
                                      related_name='lab_tests')
    test_name = models.CharField(max_length=255)
    ordered_date = models.DateField(auto_now_add=True)
    test_date = models.DateField(null=True, blank=True)
    result = models.TextField(blank=True)
    normal_range = models.CharField(max_length=100, blank=True)
    is_completed = models.BooleanField(default=False)
    
    class Meta:
        db_table = 'records_labtest'
    
    def __str__(self):
        return f"{self.test_name} - {self.medical_record.patient.user.email}"
