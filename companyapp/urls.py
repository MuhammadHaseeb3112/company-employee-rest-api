from django.urls import path, include
from rest_framework import routers
from companyapp.views import CompanyViewSet, EmployeeViewSet


router = routers.DefaultRouter()
router.register(r'companies', CompanyViewSet)
router.register(r'employees', EmployeeViewSet)



urlpatterns = [
    path('', include(router.urls)),
]
