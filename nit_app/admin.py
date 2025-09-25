from django.contrib import admin
from .models import Subject, Teacher, Student, ClassMates, Schedule

admin.site.register(Subject)
admin.site.register(Teacher)
admin.site.register(Student)
admin.site.register(ClassMates)
admin.site.register(Schedule)