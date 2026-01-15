from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, BasePermission
from django.db.models import Q
from .models import MedicalRecord, Prescription, LabTest
from .serializers import (
    MedicalRecordSerializer, MedicalRecordCreateSerializer,
    PrescriptionSerializer, LabTestSerializer
)


class IsDoctorOrAdmin(BasePermission):
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and \
               request.user.role in ['DOCTOR', 'ADMIN']


class IsPatientOrDoctor(BasePermission):
    def has_object_permission(self, request, view, obj):
        return request.user.role == 'PATIENT' and obj.patient.user == request.user or \
               request.user.role == 'DOCTOR' and obj.doctor.user == request.user or \
               request.user.role == 'ADMIN'


class MedicalRecordViewSet(viewsets.ModelViewSet):
    queryset = MedicalRecord.objects.select_related('patient', 'doctor').all()
    serializer_class = MedicalRecordSerializer
    permission_classes = [IsAuthenticated]
    
    def get_serializer_class(self):
        if self.action == 'create':
            return MedicalRecordCreateSerializer
        return MedicalRecordSerializer
    
    def get_queryset(self):
        queryset = MedicalRecord.objects.select_related('patient', 'doctor').all()
        
        if self.request.user.role == 'PATIENT':
            queryset = queryset.filter(patient__user=self.request.user)
        elif self.request.user.role == 'DOCTOR':
            queryset = queryset.filter(doctor__user=self.request.user)
        
        # Filtering by patient
        patient_id = self.request.query_params.get('patient_id')
        if patient_id:
            queryset = queryset.filter(patient_id=patient_id)
        
        # Filtering by disease
        disease = self.request.query_params.get('disease')
        if disease:
            queryset = queryset.filter(disease_name__icontains=disease)
        
        # Filtering by date range
        from_date = self.request.query_params.get('from_date')
        to_date = self.request.query_params.get('to_date')
        
        if from_date:
            queryset = queryset.filter(visit_date__gte=from_date)
        if to_date:
            queryset = queryset.filter(visit_date__lte=to_date)
        
        return queryset
    
    def create(self, request, *args, **kwargs):
        if request.user.role != 'DOCTOR':
            return Response({'detail': 'Only doctors can create medical records'},
                          status=status.HTTP_403_FORBIDDEN)
        
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        medical_record = serializer.save(doctor=request.user.doctor_profile)
        return Response(MedicalRecordSerializer(medical_record).data,
                       status=status.HTTP_201_CREATED)
    
    def update(self, request, *args, **kwargs):
        record = self.get_object()
        if request.user.role == 'DOCTOR' and record.doctor.user != request.user:
            return Response({'detail': 'You can only update your own records'},
                          status=status.HTTP_403_FORBIDDEN)
        return super().update(request, *args, **kwargs)
    
    @action(detail=True, methods=['post'])
    def add_prescription(self, request, pk=None):
        record = self.get_object()
        if request.user.role == 'DOCTOR' and record.doctor.user != request.user:
            return Response({'detail': 'Permission denied'}, status=status.HTTP_403_FORBIDDEN)
        
        serializer = PrescriptionSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        prescription = serializer.save(medical_record=record)
        return Response(PrescriptionSerializer(prescription).data, status=status.HTTP_201_CREATED)
    
    @action(detail=True, methods=['post'])
    def add_lab_test(self, request, pk=None):
        record = self.get_object()
        if request.user.role == 'DOCTOR' and record.doctor.user != request.user:
            return Response({'detail': 'Permission denied'}, status=status.HTTP_403_FORBIDDEN)
        
        serializer = LabTestSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        lab_test = serializer.save(medical_record=record)
        return Response(LabTestSerializer(lab_test).data, status=status.HTTP_201_CREATED)
