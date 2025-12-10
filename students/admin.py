from django.contrib import admin
from .models import Grade, Section, Teacher, Student

@admin.register(Grade)
class GradeAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)


@admin.register(Section)
class SectionAdmin(admin.ModelAdmin):
    list_display = ("grade", "name")
    list_filter = ("grade",)
    search_fields = ("name",)


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ("user", "specialization", "phone")
    search_fields = ("user__username", "user__first_name", "specialization")


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("user", "grade", "section", "parent_phone")
    list_filter = ("grade", "section")
    search_fields = ("user__username", "user__first_name", "parent_phone")
