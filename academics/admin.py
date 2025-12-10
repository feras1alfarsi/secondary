from django.contrib import admin
from .models import Subject, Schedule, Assignment, StudentGrade

@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ("name", "grade", "teacher")
    list_filter = ("grade", "teacher")
    search_fields = ("name",)


@admin.register(Schedule)
class ScheduleAdmin(admin.ModelAdmin):
    list_display = ("section", "subject", "day", "time")
    list_filter = ("day", "section", "subject")
    search_fields = ("section__name", "subject__name")


@admin.register(Assignment)
class AssignmentAdmin(admin.ModelAdmin):
    list_display = ("title", "subject", "deadline")
    list_filter = ("subject",)
    search_fields = ("title",)


@admin.register(StudentGrade)
class StudentGradeAdmin(admin.ModelAdmin):
    list_display = ("student", "subject", "grade", "date")
    list_filter = ("subject", "date")
    search_fields = ("student__user__username", "subject__name")
