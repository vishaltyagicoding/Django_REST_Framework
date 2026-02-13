from .views import StudentAPIView
from django.urls import path

urlpatterns = [
    path('students/', StudentAPIView.as_view(), name='student-list'),
    path('students/<int:pk>/', StudentAPIView.as_view(), name='student-detail'),

]