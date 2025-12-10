from django.db import models
from students.models import Grade, Section, Teacher, Student

class Subject(models.Model):
    name = models.CharField(max_length=100)
    grade = models.ForeignKey(Grade, on_delete=models.CASCADE)
    teacher = models.ForeignKey(Teacher, on_delete=models.SET_NULL, null=True)

    class Meta:
        verbose_name = "مادة دراسية"
        verbose_name_plural = "المواد الدراسية"

    def __str__(self):
        return f"{self.name} - {self.grade}"


class Schedule(models.Model):
    section = models.ForeignKey(Section, on_delete=models.CASCADE)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    day = models.CharField(max_length=20)  # مثال: Sunday - Monday
    time = models.CharField(max_length=50) # مثال: 10:00 - 11:00

    class Meta:
        verbose_name = "جدول دراسي"
        verbose_name_plural = "الجداول الدراسية"

    def __str__(self):
        return f"{self.section} - {self.subject} - {self.day}"


class Assignment(models.Model):
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    description = models.TextField()
    file = models.FileField(upload_to='assignments/', blank=True, null=True)
    deadline = models.DateField()

    class Meta:
        verbose_name = "واجب"
        verbose_name_plural = "الواجبات"

    def __str__(self):
        return self.title


class StudentGrade(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    grade = models.FloatField()  # درجة الطالب
    date = models.DateField(auto_now_add=True)

    class Meta:
        verbose_name = "درجة طالب"
        verbose_name_plural = "درجات الطلاب"

    def __str__(self):
        return f"{self.student} - {self.subject} : {self.grade}"
