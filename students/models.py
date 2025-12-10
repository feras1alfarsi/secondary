from django.db import models
from django.contrib.auth.models import User

class Grade(models.Model):
    name = models.CharField(max_length=50)  # مثل: الصف الأول الثانوي

    class Meta:
        verbose_name = "صف"
        verbose_name_plural = "الصفوف"

    def __str__(self):
        return self.name


class Section(models.Model):
    grade = models.ForeignKey(Grade, on_delete=models.CASCADE)
    name = models.CharField(max_length=50)  # مثل: شعبة A أو 1

    class Meta:
        verbose_name = "شعبة"
        verbose_name_plural = "الشعب"

    def __str__(self):
        return f"{self.grade} - {self.name}"


class Teacher(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    specialization = models.CharField(max_length=100)
    phone = models.CharField(max_length=20, blank=True)

    class Meta:
        verbose_name = "معلم"
        verbose_name_plural = "المعلمون"

    def __str__(self):
        return self.user.get_full_name()


class Student(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    grade = models.ForeignKey(Grade, on_delete=models.SET_NULL, null=True)
    section = models.ForeignKey(Section, on_delete=models.SET_NULL, null=True)
    parent_phone = models.CharField(max_length=20, blank=True)
    birth_date = models.DateField(null=True, blank=True)

    class Meta:
        verbose_name = "طالب"
        verbose_name_plural = "الطلاب"

    def __str__(self):
        return self.user.get_full_name()
