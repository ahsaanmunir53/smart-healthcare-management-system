from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, BasePermission
from django.db.models import Q
from .models import Doctor, Availability
from .serializers import (
    DoctorSerializer, DoctorRegistrationSerializer,
    DoctorUpdateSerializer, AvailabilitySerializer
)


class IsDoctorOrAdmin(BasePermission):
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated


class DoctorViewSet(viewsets.ModelViewSet):
    queryset = Doctor.objects.select_related('user', 'hospital', 'department').all()
    serializer_class = DoctorSerializer
    permission_classes = [IsAuthenticated]
    
    def get_serializer_class(self):
        if self.action == 'create':
            return DoctorRegistrationSerializer
        elif self.action in ['update', 'partial_update']:
            return DoctorUpdateSerializer
        return DoctorSerializer
    
    def get_queryset(self):
        queryset = Doctor.objects.select_related('user', 'hospital', 'department').all()
        
        hospital_id = self.request.query_params.get('hospital_id')
        if hospital_id:
            queryset = queryset.filter(hospital_id=hospital_id)
        
        specialization = self.request.query_params.get('specialization')
        if specialization:
            queryset = queryset.filter(specialization__icontains=specialization)
        
        department_id = self.request.query_params.get('department_id')
        if department_id:
            queryset = queryset.filter(department_id=department_id)
        
        is_available = self.request.query_params.get('is_available')
        if is_available in ['true', '1']:
            queryset = queryset.filter(is_available=True)
        
        return queryset
    
    def create(self, request, *args, **kwargs):
        if request.user.role not in ['ADMIN', 'HOSPITAL']:
            return Response({'detail': 'Permission denied'}, status=status.HTTP_403_FORBIDDEN)
        
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        doctor = serializer.save()
        return Response(DoctorSerializer(doctor).data, status=status.HTTP_201_CREATED)
    
    def update(self, request, *args, **kwargs):
        doctor = self.get_object()
        if request.user.role == 'DOCTOR' and doctor.user != request.user:
            return Response({'detail': 'You can only update your own profile'}, 
                          status=status.HTTP_403_FORBIDDEN)
        return super().update(request, *args, **kwargs)
    
    @action(detail=True, methods=['get'])
    def availabilities(self, request, pk=None):
        doctor = self.get_object()
        availabilities = doctor.availabilities.all()
        serializer = AvailabilitySerializer(availabilities, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['post'])
    def set_availability(self, request, pk=None):
        doctor = self.get_object()
        if request.user.role == 'DOCTOR' and doctor.user != request.user:
            return Response({'detail': 'Permission denied'}, status=status.HTTP_403_FORBIDDEN)
        
        serializer = AvailabilitySerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        availability = serializer.save(doctor=doctor)
        return Response(AvailabilitySerializer(availability).data, status=status.HTTP_201_CREATED)
    
    @action(detail=False, methods=['get'])
    def search(self, request):
        search_term = request.query_params.get('q', '')
        queryset = self.get_queryset()
        
        if search_term:
            queryset = queryset.filter(
                Q(user__first_name__icontains=search_term) |
                Q(user__last_name__icontains=search_term) |
                Q(specialization__icontains=search_term)
            )
        
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)
