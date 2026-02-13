from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Student
from .serializers import StudentSerializer
from rest_framework import status as st

# Create your views here.

class StudentAPIView(APIView):
    def get(self, request, pk=None):
        if pk is not None:
            try:
                student = Student.objects.get(pk=pk)
                serializer = StudentSerializer(student)
                return Response(serializer.data, status=st.HTTP_200_OK)
            except Student.DoesNotExist:
                return Response({'error': 'Student not found'}, status=st.HTTP_404_NOT_FOUND)
        students = Student.objects.all()
        serializer = StudentSerializer(students, many=True)
        return Response(serializer.data, status=st.HTTP_200_OK)

    def post(self, request):
        # Check if request.data is a list (bulk create) or dict (single create)
        if isinstance(request.data, list):
            # Bulk create - multiple students
            serializer = StudentSerializer(data=request.data, many=True)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=st.HTTP_201_CREATED)
            return Response(serializer.errors, status=st.HTTP_400_BAD_REQUEST)
        else:
            # Single create - one student
            serializer = StudentSerializer(data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=st.HTTP_201_CREATED)
            return Response(serializer.errors, status=st.HTTP_400_BAD_REQUEST)
    
    def put(self, request, pk=None):
        try:
            student = Student.objects.get(pk=pk)
        except Student.DoesNotExist:
            return Response({'error': 'Student not found'}, status=st.HTTP_404_NOT_FOUND)
        
        serializer = StudentSerializer(student, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=st.HTTP_200_OK)
        return Response(serializer.errors, status=st.HTTP_400_BAD_REQUEST)
    
    def patch(self, request, pk=None):
        try:
            student = Student.objects.get(pk=pk)
        except Student.DoesNotExist:
            return Response({'error': 'Student not found'}, status=st.HTTP_404_NOT_FOUND)
        
        serializer = StudentSerializer(student, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=st.HTTP_200_OK)
        return Response(serializer.errors, status=st.HTTP_400_BAD_REQUEST)
    
    def delete(self, request, pk=None):
        try:
            student = Student.objects.get(pk=pk)
            student.delete()
            return Response(status=st.HTTP_204_NO_CONTENT)
        except Student.DoesNotExist:
            return Response({'error': 'Student not found'}, status=st.HTTP_404_NOT_FOUND)