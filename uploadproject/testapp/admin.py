from django.contrib import admin
from testapp import models
# Register your models here.
class ImageAdmin(admin.ModelAdmin):
    list_display=["id","img"]

admin.site.register(models.Image,ImageAdmin)