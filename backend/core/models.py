from django.conf import settings
from django.db import models

class Patient(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='patient_profile')
    age = models.IntegerField()
    gender = models.CharField(max_length=10)
    blood_group = models.CharField(max_length=10)
    medical_history = models.TextField(blank=True)

    def __str__(self):
        return f"Patient: {self.user.username}"

class Doctor(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='doctor_profile')
    specialization = models.CharField(max_length=100)
    availability = models.JSONField(default=dict, blank=True)  # e.g., {'monday': '9-5'}
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"Dr. {self.user.username} ({self.specialization})"

class Appointment(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='appointments')
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, related_name='appointments')
    date = models.DateTimeField()
    status = models.CharField(max_length=10, choices=[('scheduled','Scheduled'),('completed','Completed'),('canceled','Canceled')], default='scheduled')

    def __str__(self):
        return f"Appointment {self.id} - {self.patient.user.username} with {self.doctor.user.username}"

class MedicalData(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='medical_data')
    symptoms = models.TextField()
    lab_results = models.JSONField(blank=True, default=dict)
    diagnosis = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"MedicalData {self.id} ({self.patient.user.username})"


