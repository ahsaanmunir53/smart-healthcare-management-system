from rest_framework import viewsets
from .models import Patient, Doctor, Appointment, MedicalData
from .serializers import PatientSerializer, DoctorSerializer, AppointmentSerializer, MedicalDataSerializer
from .permissions import IsAdmin, IsDoctorOrAdmin, IsOwnerOrAdmin

class PatientViewSet(viewsets.ModelViewSet):
    queryset = Patient.objects.all()
    serializer_class = PatientSerializer
    permission_classes = [IsOwnerOrAdmin]

class DoctorViewSet(viewsets.ModelViewSet):
    queryset = Doctor.objects.all()
    serializer_class = DoctorSerializer
    permission_classes = [IsDoctorOrAdmin]

class AppointmentViewSet(viewsets.ModelViewSet):
    queryset = Appointment.objects.all()
    serializer_class = AppointmentSerializer
    permission_classes = [IsDoctorOrAdmin]

class MedicalDataViewSet(viewsets.ModelViewSet):
    queryset = MedicalData.objects.all()
    serializer_class = MedicalDataSerializer
    permission_classes = [IsDoctorOrAdmin]
