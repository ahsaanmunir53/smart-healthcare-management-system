from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, BasePermission
from django.shortcuts import get_object_or_404
from .models import Hospital, Department
from .serializers import (
    HospitalSerializer, HospitalCreateUpdateSerializer,
    DepartmentSerializer, DepartmentCreateUpdateSerializer
)


class IsAdmin(BasePermission):
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and request.user.role == 'ADMIN'


class IsHospitalAdmin(BasePermission):
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and request.user.role == 'HOSPITAL'
    
    def has_object_permission(self, request, view, obj):
        return obj.created_by == request.user


class HospitalViewSet(viewsets.ModelViewSet):
    queryset = Hospital.objects.all()
    serializer_class = HospitalSerializer
    permission_classes = [IsAuthenticated]
    
    def get_serializer_class(self):
        if self.action in ['create', 'update', 'partial_update']:
            return HospitalCreateUpdateSerializer
        return HospitalSerializer
    
    def create(self, request, *args, **kwargs):
        if request.user.role != 'ADMIN':
            return Response({'detail': 'Only admins can create hospitals'}, 
                          status=status.HTTP_403_FORBIDDEN)
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        hospital = serializer.save(created_by=request.user)
        return Response(HospitalSerializer(hospital).data, status=status.HTTP_201_CREATED)
    
    def destroy(self, request, *args, **kwargs):
        if request.user.role != 'ADMIN':
            return Response({'detail': 'Only admins can delete hospitals'}, 
                          status=status.HTTP_403_FORBIDDEN)
        return super().destroy(request, *args, **kwargs)
    
    @action(detail=True, methods=['get'])
    def departments(self, request, pk=None):
        hospital = self.get_object()
        departments = hospital.departments.all()
        serializer = DepartmentSerializer(departments, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['post'], permission_classes=[IsAuthenticated])
    def add_department(self, request, pk=None):
        hospital = self.get_object()
        if request.user.role not in ['ADMIN', 'HOSPITAL']:
            return Response({'detail': 'Permission denied'}, status=status.HTTP_403_FORBIDDEN)
        
        serializer = DepartmentCreateUpdateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        department = serializer.save(hospital=hospital)
        return Response(DepartmentSerializer(department).data, status=status.HTTP_201_CREATED)
    
    @action(detail=True, methods=['post'])
    def verify(self, request, pk=None):
        if request.user.role != 'ADMIN':
            return Response({'detail': 'Only admins can verify hospitals'}, 
                          status=status.HTTP_403_FORBIDDEN)
        hospital = self.get_object()
        hospital.is_verified = True
        hospital.save()
        return Response({'detail': 'Hospital verified successfully'}, status=status.HTTP_200_OK)


class DepartmentViewSet(viewsets.ModelViewSet):
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer
    permission_classes = [IsAuthenticated]
    
    def get_serializer_class(self):
        if self.action in ['create', 'update', 'partial_update']:
            return DepartmentCreateUpdateSerializer
        return DepartmentSerializer
    
    def get_queryset(self):
        hospital_id = self.request.query_params.get('hospital_id')
        if hospital_id:
            return Department.objects.filter(hospital_id=hospital_id)
        return Department.objects.all()
