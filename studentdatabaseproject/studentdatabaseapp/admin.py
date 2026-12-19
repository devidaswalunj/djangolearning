from django.contrib import admin
from studentdatabaseapp import models
# Register your models here.
class StudentAdmin(admin.ModelAdmin):
           list_display = ['student_id', 'first_name', 'middle_name', 'last_name', 'gender','date_of_birth','email', 'phone_number',
                 'years_of_admission', 'fee', 'course_name', 'photo' ]

admin.site.register(models.Student, StudentAdmin)