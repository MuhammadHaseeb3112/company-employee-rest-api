from rest_framework.decorators import action
from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework.permissions import IsAuthenticated

from .models import Company, Employee
from .serializers import CompanySerializer, EmployeeSerializer


class CompanyViewSet(viewsets.ModelViewSet):

    queryset = Company.objects.all()
    serializer_class = CompanySerializer

    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    @action(detail=True, methods=['get'])
    def employees(self, request, pk=None):

        company = self.get_object()

        serializer = EmployeeSerializer(
            company.employees.all(),
            many=True,
            context={'request': request}
        )

        return Response(serializer.data)


class EmployeeViewSet(viewsets.ModelViewSet):

    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer

    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]