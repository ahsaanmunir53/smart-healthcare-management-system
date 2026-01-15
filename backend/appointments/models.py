from django.db import models
from django.utils import timezone
from doctors.models import Doctor
from patients.models import Patient
from hospitals.models import Hospital


class Appointment(models.Model):
    STATUS_CHOICES = [
        ('PENDING', 'Pending'),
        ('APPROVED', 'Approved'),
        ('COMPLETED', 'Completed'),
        ('CANCELLED', 'Cancelled'),
        ('RESCHEDULED', 'Rescheduled'),
    ]
    
    APPOINTMENT_TYPE_CHOICES = [
        ('IN_PERSON', 'In-Person'),
        ('TELEMEDICINE', 'Telemedicine'),
    ]
    
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='appointments')
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, related_name='appointments')
    hospital = models.ForeignKey(Hospital, on_delete=models.SET_NULL, null=True,
                                related_name='appointments')
    appointment_date = models.DateTimeField()
    appointment_type = models.CharField(max_length=20, choices=APPOINTMENT_TYPE_CHOICES,
                                       default='IN_PERSON')
    reason_for_visit = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PENDING')
    notes_from_doctor = models.TextField(blank=True)
    diagnosis_code = models.CharField(max_length=50, blank=True)
    fee = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    is_paid = models.BooleanField(default=False)
    payment_method = models.CharField(max_length=50, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'appointments_appointment'
        ordering = ['-appointment_date']
        indexes = [
            models.Index(fields=['patient', 'appointment_date']),
            models.Index(fields=['doctor', 'appointment_date']),
        ]
    
    def __str__(self):
        return f"{self.patient.user.email} - Dr. {self.doctor.user.first_name} ({self.appointment_date})"
    
    @property
    def is_upcoming(self):
        return self.appointment_date > timezone.now() and self.status != 'CANCELLED'


class AppointmentSlot(models.Model):
    """Manages available appointment slots for doctors"""
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, related_name='appointment_slots')
    date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()
    is_available = models.BooleanField(default=True)
    max_appointments = models.IntegerField(default=1)
    current_appointments = models.IntegerField(default=0)
    
    class Meta:
        db_table = 'appointments_appointmentslot'
        unique_together = ('doctor', 'date', 'start_time')
    
    def __str__(self):
        return f"{self.doctor.user.email} - {self.date} {self.start_time}-{self.end_time}"


class AppointmentRating(models.Model):
    """Patient ratings for completed appointments"""
    appointment = models.OneToOneField(Appointment, on_delete=models.CASCADE,
                                      related_name='rating')
    rating = models.IntegerField(choices=[(i, i) for i in range(1, 6)])
    comment = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'appointments_appointmentrating'
    
    def __str__(self):
        return f"Rating: {self.rating} - {self.appointment.id}"
