from django.urls import path
from .views import *

urlpatterns = [
    path('students/', StudentListAPIView.as_view(), name='student-list-create'),
    path('students/create/', StudentCreateAPIView.as_view(), name='student-create'),
    path('students/<int:pk>/', StudentRetrieveUpdateDestroyAPIView.as_view(), name='student-retrieve-update-destroy'),
]