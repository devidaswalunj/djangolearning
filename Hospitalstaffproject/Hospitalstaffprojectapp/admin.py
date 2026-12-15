from django.contrib import admin
from Hospitalstaffprojectapp import models
# Register your models here.

class DoctorAdmin(admin.ModelAdmin):
    list_display = [
        'doctor_id',
        'first_name',
        'middle_name',
        'last_name',
        'gender',
        'date_of_birth',
        'email',
        'phone_number',
        'registration_number',
        'years_of_experience',
        'consultation_fee',
        'bio',
        'profile_photo_url',
    ]


admin.site.register(models.Doctor, DoctorAdmin)