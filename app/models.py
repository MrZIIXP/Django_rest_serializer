from django.db import models


class Teacher(models.Model):
    name = models.CharField(max_length=100)
    experience = models.IntegerField()

    def __str__(self):
        return self.name


class Course(models.Model):
    title = models.CharField(max_length=100, unique=True)
    price = models.IntegerField()
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE, related_name='courses')

    def __str__(self):
        return self.title


class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='students')

    def __str__(self):
        return self.name
