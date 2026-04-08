from django.urls import path

from .views import (
    course_detail_view,
    courses_view,
    student_detail_view,
    students_view,
    teacher_detail_view,
    teachers_view,
)

urlpatterns = [
    path('teachers/', teachers_view),
    path('teachers/<int:pk>/', teacher_detail_view),
    path('courses/', courses_view),
    path('courses/<int:pk>/', course_detail_view),
    path('students/', students_view),
    path('students/<int:pk>/', student_detail_view),
]
