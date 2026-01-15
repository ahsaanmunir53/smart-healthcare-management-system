from django.contrib import admin
from .models import Patient

@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ['user', 'age', 'blood_group', 'city']
    list_filter = ['blood_group', 'gender', 'city']
    search_fields = ['user__email', 'user__first_name', 'user__last_name']
