from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    person, job,
    PersonAPIView, JobAPIView,
    PersonViewSet, JobViewSet,
    RegisterUserAPIView, LoginAPIView, LogoutAPIView
)

router = DefaultRouter()
router.register(r'person', PersonViewSet, basename='person')
router.register(r'job', JobViewSet, basename='job')

urlpatterns = [
    # Function-based Views
    path('persons/', person, name='person-fbv'),
    path('jobs/', job, name='job-fbv'),

    # Class-based APIViews
    path('personss/', PersonAPIView.as_view(), name='person-api'),
    path('jobss/', JobAPIView.as_view(), name='job-api'),

    path('register/', RegisterUserAPIView.as_view(), name='register-user'),
    path('login/', LoginAPIView.as_view(), name="login_user"),
    path(
    'logout/',
    LogoutAPIView.as_view(),
    name='logout-user'
),
    # ViewSets (Router-based)
    path('', include(router.urls)),
]

