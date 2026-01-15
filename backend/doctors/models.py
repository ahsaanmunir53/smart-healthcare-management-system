from django.db import models
from accounts.models import User
from hospitals.models import Hospital, Department
from django.core.validators import MinValueValidator, MaxValueValidator


class Doctor(models.Model):
    GENDER_CHOICES = [
        ('MALE', 'Male'),
        ('FEMALE', 'Female'),
        ('OTHER', 'Other'),
    ]
    
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='doctor_profile',
                               limit_choices_to={'role': 'DOCTOR'})
    hospital = models.ForeignKey(Hospital, on_delete=models.CASCADE, related_name='doctors')
    department = models.ForeignKey(Department, on_delete=models.SET_NULL, null=True,
                                  related_name='doctors')
    specialization = models.CharField(max_length=255)
    license_number = models.CharField(max_length=100, unique=True)
    years_of_experience = models.IntegerField(validators=[MinValueValidator(0), MaxValueValidator(70)])
    education = models.TextField(blank=True)
    bio = models.TextField(blank=True)
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES)
    date_of_birth = models.DateField(null=True, blank=True)
    is_available = models.BooleanField(default=True)
    consultation_fee = models.DecimalField(max_digits=10, decimal_places=2, default=500.00)
    working_hours_start = models.TimeField(default='09:00')
    working_hours_end = models.TimeField(default='17:00')
    rating = models.FloatField(default=0.0, validators=[MinValueValidator(0), MaxValueValidator(5)])
    total_consultations = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'doctors_doctor'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Dr. {self.user.first_name} {self.user.last_name}"


class Availability(models.Model):
    DAYS = [
        (0, 'Monday'),
        (1, 'Tuesday'),
        (2, 'Wednesday'),
        (3, 'Thursday'),
        (4, 'Friday'),
        (5, 'Saturday'),
        (6, 'Sunday'),
    ]
    
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, related_name='availabilities')
    day_of_week = models.IntegerField(choices=DAYS)
    start_time = models.TimeField()
    end_time = models.TimeField()
    is_available = models.BooleanField(default=True)
    
    class Meta:
        db_table = 'doctors_availability'
        unique_together = ('doctor', 'day_of_week')
    
    def __str__(self):
        return f"{self.doctor.user.email} - {self.get_day_of_week_display()}"
