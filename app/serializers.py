from rest_framework import serializers
from .models import Course, Student, Teacher


class TeacherSerializer(serializers.ModelSerializer):
    class Meta:
        model = Teacher
        fields = '__all__'



class CourseSerializer(serializers.ModelSerializer):
    teacher = serializers.PrimaryKeyRelatedField(
        queryset=Teacher.objects.all(),
        write_only=False,
    )


    def to_representation(self, data):
        rep = super().to_representation(data)
        teacher_data = TeacherSerializer(data.teacher).data
        rep['teacher'] = teacher_data
        return rep

    class Meta:
        model = Course
        fields = ['id', 'title', 'price', 'teacher']

    def validate_price(self, value):
        if value <= 0:
            raise serializers.ValidationError('Price must be greater than 0.')
        return value
    

class StudentSerializer(serializers.ModelSerializer):
    course = CourseSerializer(read_only=True)
    course_id = serializers.PrimaryKeyRelatedField(
        queryset=Course.objects.all(),
        source='course',
        write_only=True,
    )
    course_info = serializers.SerializerMethodField()

    class Meta:
        model = Student
        fields = ['id', 'name', 'age', 'course', 'course_id', 'course_info']

    def get_course_info(self, obj):
        return f'{obj.course.title} - {obj.course.teacher.name}'

    def validate_age(self, value):
        if value <= 10:
            raise serializers.ValidationError('Age must be greater than 10.')
        return value

    def validate(self, data):
        if len(data['name'].strip()) < 3:
            raise serializers.ValidationError({'name': 'Name must be at least 3 characters long.'})
        return data
