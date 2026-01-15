from django.contrib import admin
from .models import MedicalRecord, Prescription, LabTest

class PrescriptionInline(admin.TabularInline):
    model = Prescription

class LabTestInline(admin.TabularInline):
    model = LabTest

@admin.register(MedicalRecord)
class MedicalRecordAdmin(admin.ModelAdmin):
    list_display = ['patient', 'doctor', 'disease_name', 'visit_date', 'is_resolved']
    list_filter = ['disease_name', 'visit_date', 'is_resolved']
    search_fields = ['patient__user__email', 'doctor__user__email']
    inlines = [PrescriptionInline, LabTestInline]

@admin.register(Prescription)
class PrescriptionAdmin(admin.ModelAdmin):
    list_display = ['medicine_name', 'dosage', 'frequency']
    search_fields = ['medicine_name']

@admin.register(LabTest)
class LabTestAdmin(admin.ModelAdmin):
    list_display = ['test_name', 'ordered_date', 'is_completed']
    list_filter = ['is_completed']
    search_fields = ['test_name']
