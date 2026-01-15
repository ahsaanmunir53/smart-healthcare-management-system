from django.contrib import admin
from .models import Appointment, AppointmentSlot, AppointmentRating

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ['patient', 'doctor', 'appointment_date', 'status', 'is_paid']
    list_filter = ['status', 'appointment_date', 'appointment_type']
    search_fields = ['patient__user__email', 'doctor__user__email']

@admin.register(AppointmentSlot)
class AppointmentSlotAdmin(admin.ModelAdmin):
    list_display = ['doctor', 'date', 'start_time', 'end_time', 'is_available']
    list_filter = ['date', 'is_available']
    search_fields = ['doctor__user__email']

@admin.register(AppointmentRating)
class AppointmentRatingAdmin(admin.ModelAdmin):
    list_display = ['appointment', 'rating', 'created_at']
    list_filter = ['rating']
