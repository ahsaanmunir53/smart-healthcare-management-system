from django.contrib import admin
from .models import Doctor, Availability

@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ['user', 'hospital', 'specialization', 'is_available', 'rating']
    list_filter = ['hospital', 'specialization', 'is_available']
    search_fields = ['user__email', 'user__first_name', 'user__last_name']

@admin.register(Availability)
class AvailabilityAdmin(admin.ModelAdmin):
    list_display = ['doctor', 'day_of_week', 'start_time', 'end_time']
    list_filter = ['doctor', 'day_of_week']
