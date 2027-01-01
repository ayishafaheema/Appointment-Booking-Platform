from django.contrib import admin

from .models import (
    Department,
    Doctor,
    DoctorAvailability,
    DoctorUnavailability,
    AppointmentSlot,)

admin.site.register(Department)
admin.site.register(Doctor)
admin.site.register(DoctorAvailability)
admin.site.register(DoctorUnavailability)
admin.site.register(AppointmentSlot)
