from rest_framework.decorators import api_view
from django.shortcuts import get_object_or_404
from rest_framework.response import Response

from .models import Course, Student, Teacher
from .serializers import CourseSerializer, StudentSerializer, TeacherSerializer


@api_view(['GET', 'POST'])
def teachers_view(request):
   if request.method == 'GET':
      teachers = Teacher.objects.all()
      serializer = TeacherSerializer(teachers, many=True)
      return Response(serializer.data)

   serializer = TeacherSerializer(data=request.data)
   if serializer.is_valid():
      serializer.save()
      return Response(serializer.data)
   return Response(serializer.errors)


@api_view(['GET', 'PUT', 'DELETE'])
def teacher_detail_view(request, pk):
   teacher = get_object_or_404(Teacher, pk=pk)

   if request.method == 'GET':
      serializer = TeacherSerializer(teacher)
      return Response(serializer.data)

   if request.method == 'PUT':
      serializer = TeacherSerializer(teacher, data=request.data)
      if serializer.is_valid():
         serializer.save()
         return Response(serializer.data)
      return Response(serializer.errors)

   teacher.delete()
   return Response({'message': 'delete succesfully'})


@api_view(['GET', 'POST'])
def courses_view(request):
   if request.method == 'GET':
      courses = Course.objects.select_related('teacher').all()
      serializer = CourseSerializer(courses, many=True)
      return Response(serializer.data)

   serializer = CourseSerializer(data=request.data)
   if serializer.is_valid():
      serializer.save()
      return Response(serializer.data)
   return Response(serializer.errors)


@api_view(['GET', 'PUT', 'DELETE'])
def course_detail_view(request, pk):
   course = get_object_or_404(Course.objects.select_related('teacher'), pk=pk)

   if request.method == 'GET':
      serializer = CourseSerializer(course)
      return Response(serializer.data)

   if request.method == 'PUT':
      serializer = CourseSerializer(course, data=request.data)
      if serializer.is_valid():
         serializer.save()
         return Response(serializer.data)
      return Response(serializer.errors)

   course.delete()
   return Response({'message': 'delete succesfully'})


@api_view(['GET', 'POST'])
def students_view(request):
   if request.method == 'GET':
      students = Student.objects.select_related('course__teacher').all()
      serializer = StudentSerializer(students, many=True)
      return Response(serializer.data)

   serializer = StudentSerializer(data=request.data)
   if serializer.is_valid():
      serializer.save()
      return Response(serializer.data)
   return Response(serializer.errors)


@api_view(['GET', 'PUT', 'DELETE'])
def student_detail_view(request, pk):
   student = get_object_or_404(Student.objects.select_related('course__teacher'), pk=pk)

   if request.method == 'GET':
      serializer = StudentSerializer(student)
      return Response(serializer.data)

   if request.method == 'PUT':
      serializer = StudentSerializer(student, data=request.data)
      if serializer.is_valid():
         serializer.save()
         return Response(serializer.data)
      return Response(serializer.errors)

   student.delete()
   return Response({'message': 'delete succesfully'})
