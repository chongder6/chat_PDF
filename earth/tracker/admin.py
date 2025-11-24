from django.contrib import admin

from .models import Student, Subject, Grade


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'roll_no')


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
        list_display = ('name',)


@admin.register(Grade)
class GradeAdmin(admin.ModelAdmin):
    list_display = ('student', 'subject', 'score', 'date')
    list_filter = ('subject', 'date')
