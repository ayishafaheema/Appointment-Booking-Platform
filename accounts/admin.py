from django.contrib import admin

from accounts.models import  User, PatientProfile

# Register your models here.
admin.site.register(User)
admin.site.register(PatientProfile)