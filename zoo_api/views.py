# zoo_api/views.py

from rest_framework import viewsets
from .models import Zoo
from .serializers import ZooCreateUpdateSerializer, ZooListSerializer

class ZooViewSet(viewsets.ModelViewSet):
    queryset = Zoo.objects.all()

    def get_serializer_class(self):
        if self.action in ['list', 'retrieve']:
            return ZooListSerializer
        return ZooCreateUpdateSerializer