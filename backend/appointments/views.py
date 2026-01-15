from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, BasePermission
from django.utils import timezone
from django.db.models import Q
from .models import Appointment, AppointmentSlot, AppointmentRating
from .serializers import (
    AppointmentSerializer, AppointmentCreateSerializer,
    AppointmentUpdateSerializer, AppointmentSlotSerializer,
    AppointmentRatingSerializer
)


class AppointmentViewSet(viewsets.ModelViewSet):
    queryset = Appointment.objects.select_related('patient', 'doctor', 'hospital').all()
    serializer_class = AppointmentSerializer
    permission_classes = [IsAuthenticated]
    
    def get_serializer_class(self):
        if self.action == 'create':
            return AppointmentCreateSerializer
        elif self.action in ['update', 'partial_update']:
            return AppointmentUpdateSerializer
        return AppointmentSerializer
    
    def get_queryset(self):
        queryset = Appointment.objects.select_related('patient', 'doctor', 'hospital').all()
        
        if self.request.user.role == 'PATIENT':
            queryset = queryset.filter(patient__user=self.request.user)
        elif self.request.user.role == 'DOCTOR':
            queryset = queryset.filter(doctor__user=self.request.user)
        elif self.request.user.role == 'HOSPITAL':
            queryset = queryset.filter(hospital__created_by=self.request.user)
        
        # Filter by status
        status_filter = self.request.query_params.get('status')
        if status_filter:
            queryset = queryset.filter(status=status_filter)
        
        # Filter by appointment date
        from_date = self.request.query_params.get('from_date')
        to_date = self.request.query_params.get('to_date')
        
        if from_date:
            queryset = queryset.filter(appointment_date__gte=from_date)
        if to_date:
            queryset = queryset.filter(appointment_date__lte=to_date)
        
        # Filter upcoming only
        upcoming_only = self.request.query_params.get('upcoming')
        if upcoming_only in ['true', '1']:
            queryset = queryset.filter(appointment_date__gte=timezone.now(),
                                      status__in=['PENDING', 'APPROVED'])
        
        return queryset
    
    def create(self, request, *args, **kwargs):
        if request.user.role != 'PATIENT':
            return Response({'detail': 'Only patients can book appointments'},
                          status=status.HTTP_403_FORBIDDEN)
        
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        appointment = serializer.save(patient=request.user.patient_profile)
        return Response(AppointmentSerializer(appointment).data, status=status.HTTP_201_CREATED)
    
    def update(self, request, *args, **kwargs):
        appointment = self.get_object()
        
        if request.user.role == 'PATIENT':
            if appointment.patient.user != request.user:
                return Response({'detail': 'Permission denied'}, status=status.HTTP_403_FORBIDDEN)
            # Patients can only reschedule or cancel
            if 'status' in request.data and request.data['status'] not in ['CANCELLED']:
                return Response({'detail': 'Patients can only cancel appointments'},
                              status=status.HTTP_403_FORBIDDEN)
        elif request.user.role == 'DOCTOR':
            if appointment.doctor.user != request.user:
                return Response({'detail': 'Permission denied'}, status=status.HTTP_403_FORBIDDEN)
        
        return super().update(request, *args, **kwargs)
    
    @action(detail=True, methods=['post'])
    def approve(self, request, pk=None):
        appointment = self.get_object()
        if request.user.role != 'DOCTOR' or appointment.doctor.user != request.user:
            return Response({'detail': 'Only the assigned doctor can approve'},
                          status=status.HTTP_403_FORBIDDEN)
        
        appointment.status = 'APPROVED'
        appointment.save()
        return Response(AppointmentSerializer(appointment).data)
    
    @action(detail=True, methods=['post'])
    def reject(self, request, pk=None):
        appointment = self.get_object()
        if request.user.role != 'DOCTOR' or appointment.doctor.user != request.user:
            return Response({'detail': 'Only the assigned doctor can reject'},
                          status=status.HTTP_403_FORBIDDEN)
        
        appointment.status = 'CANCELLED'
        appointment.notes_from_doctor = request.data.get('reason', '')
        appointment.save()
        return Response(AppointmentSerializer(appointment).data)
    
    @action(detail=True, methods=['post'])
    def complete(self, request, pk=None):
        appointment = self.get_object()
        if request.user.role not in ['DOCTOR', 'ADMIN']:
            return Response({'detail': 'Permission denied'}, status=status.HTTP_403_FORBIDDEN)
        
        appointment.status = 'COMPLETED'
        appointment.save()
        return Response(AppointmentSerializer(appointment).data)
    
    @action(detail=True, methods=['post'])
    def rate(self, request, pk=None):
        appointment = self.get_object()
        if appointment.patient.user != request.user:
            return Response({'detail': 'Only the patient can rate'},
                          status=status.HTTP_403_FORBIDDEN)
        
        serializer = AppointmentRatingSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        rating = serializer.save(appointment=appointment)
        return Response(AppointmentRatingSerializer(rating).data, status=status.HTTP_201_CREATED)


class AppointmentSlotViewSet(viewsets.ModelViewSet):
    queryset = AppointmentSlot.objects.all()
    serializer_class = AppointmentSlotSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        queryset = AppointmentSlot.objects.all()
        
        doctor_id = self.request.query_params.get('doctor_id')
        if doctor_id:
            queryset = queryset.filter(doctor_id=doctor_id)
        
        date = self.request.query_params.get('date')
        if date:
            queryset = queryset.filter(date=date)
        
        # Show only available slots
        queryset = queryset.filter(is_available=True)
        
        return queryset
