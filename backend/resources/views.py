from rest_framework import viewsets
from .models import Resource
from .serializers import ResourceSerializer
from rest_framework.permissions import IsAdminUser

class ResourceViewSet(viewsets.ModelViewSet):
    queryset = Resource.objects.all()
    serializer_class = ResourceSerializer
    permission_classes = [IsAdminUser]

    def perform_update(self, serializer):
        # You can add custom optimization hooks here
        return super().perform_update(serializer)

