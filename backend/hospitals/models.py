from django.db import models
from accounts.models import User


class Hospital(models.Model):
    name = models.CharField(max_length=255, unique=True)
    address = models.TextField()
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    postal_code = models.CharField(max_length=10, blank=True)
    contact_number = models.CharField(max_length=20)
    email = models.EmailField(unique=True)
    license_number = models.CharField(max_length=100, unique=True)
    registration_certificate = models.FileField(upload_to='hospital_docs/', blank=True)
    website = models.URLField(blank=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, 
                                   limit_choices_to={'role': 'ADMIN'})
    is_verified = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    total_beds = models.IntegerField(default=100)
    department_count = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'hospitals_hospital'
        ordering = ['-created_at']
    
    def __str__(self):
        return self.name


class Department(models.Model):
    hospital = models.ForeignKey(Hospital, on_delete=models.CASCADE, related_name='departments')
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    head_of_department = models.CharField(max_length=255, blank=True)
    contact_number = models.CharField(max_length=20, blank=True)
    
    class Meta:
        db_table = 'hospitals_department'
        unique_together = ('hospital', 'name')
    
    def __str__(self):
        return f"{self.hospital.name} - {self.name}"
