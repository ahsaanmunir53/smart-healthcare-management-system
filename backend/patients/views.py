from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import Patient
from .serializers import PatientSerializer, PatientRegistrationSerializer, PatientUpdateSerializer


class PatientViewSet(viewsets.ModelViewSet):
    queryset = Patient.objects.select_related('user').all()
    serializer_class = PatientSerializer
    permission_classes = [IsAuthenticated]
    
    def get_serializer_class(self):
        if self.action == 'create':
            return PatientRegistrationSerializer
        elif self.action in ['update', 'partial_update']:
            return PatientUpdateSerializer
        return PatientSerializer
    
    def get_queryset(self):
        queryset = Patient.objects.select_related('user').all()
        
        if self.request.user.role == 'PATIENT':
            queryset = queryset.filter(user=self.request.user)
        elif self.request.user.role == 'DOCTOR':
            # Doctors can see patients they have appointments with
            from appointments.models import Appointment
            appointment_patients = Appointment.objects.filter(
                doctor__user=self.request.user
            ).values_list('patient_id', flat=True)
            queryset = queryset.filter(user_id__in=appointment_patients)
        
        return queryset
    
    def create(self, request, *args, **kwargs):
        if request.user.role not in ['ADMIN', 'PATIENT']:
            return Response({'detail': 'Permission denied'}, status=status.HTTP_403_FORBIDDEN)
        
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        patient = serializer.save()
        return Response(PatientSerializer(patient).data, status=status.HTTP_201_CREATED)
    
    def update(self, request, *args, **kwargs):
        patient = self.get_object()
        if request.user.role == 'PATIENT' and patient.user != request.user:
            return Response({'detail': 'You can only update your own profile'}, 
                          status=status.HTTP_403_FORBIDDEN)
        return super().update(request, *args, **kwargs)
    
    @action(detail=False, methods=['get'])
    def me(self, request):
        try:
            patient = request.user.patient_profile
            serializer = self.get_serializer(patient)
            return Response(serializer.data)
        except Patient.DoesNotExist:
            return Response({'detail': 'Patient profile not found'}, 
                          status=status.HTTP_404_NOT_FOUND)
