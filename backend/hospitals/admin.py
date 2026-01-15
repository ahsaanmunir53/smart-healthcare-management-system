from django.contrib import admin
from .models import Hospital, Department

@admin.register(Hospital)
class HospitalAdmin(admin.ModelAdmin):
    list_display = ['name', 'city', 'is_verified', 'is_active', 'created_at']
    list_filter = ['is_verified', 'is_active', 'city']
    search_fields = ['name', 'email', 'license_number']

@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ['name', 'hospital', 'head_of_department']
    list_filter = ['hospital']
    search_fields = ['name', 'hospital__name']
