from django.contrib import admin
from .models import Patient, Doctor, Appointment, MedicalData

@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ('user', 'age', 'gender', 'blood_group')

@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('user', 'specialization', 'is_active')

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('patient', 'doctor', 'date', 'status')

@admin.register(MedicalData)
class MedicalDataAdmin(admin.ModelAdmin):
    list_display = ('patient', 'diagnosis', 'created_at')
