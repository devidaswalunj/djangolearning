from django.contrib import admin
from testapp import models
# Register your models here.

class StudentAdmin(admin.ModelAdmin):
    list_display=['id','Student_Roll_NO','Student_Mark','Student_Name']

admin.site.register(models.Student,StudentAdmin)