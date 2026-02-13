from django.urls import path
from .views import StudentListCreateAPI, StudentRetrieveUpdateDeleteAPI

urlpatterns = [
    path('students/', StudentListCreateAPI.as_view(), name='student-list'),
    path('students/<int:pk>/', StudentRetrieveUpdateDeleteAPI.as_view(), name='student-detail'),
]