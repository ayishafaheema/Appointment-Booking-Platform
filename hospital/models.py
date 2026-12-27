from django.db import models
from django.core.exceptions import ValidationError


class Department(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name


class Doctor(models.Model):
    department = models.ForeignKey(
        Department,
        on_delete=models.PROTECT,
        related_name='doctors'
    )
    full_name = models.CharField(max_length=100)
    qualifications = models.TextField(blank=True)
    specialization = models.CharField(max_length=100, blank=True)
    email = models.EmailField(unique=True)
    phone_number = models.CharField(max_length=20, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.full_name


class DoctorAvailability(models.Model):

    class DayOfWeek(models.TextChoices):
        MONDAY = 'MONDAY', 'Monday'
        TUESDAY = 'TUESDAY', 'Tuesday'
        WEDNESDAY = 'WEDNESDAY', 'Wednesday'
        THURSDAY = 'THURSDAY', 'Thursday'
        FRIDAY = 'FRIDAY', 'Friday'
        SATURDAY = 'SATURDAY', 'Saturday'
        SUNDAY = 'SUNDAY', 'Sunday'

    doctor = models.ForeignKey(
        Doctor,
        on_delete=models.PROTECT,
        related_name='availabilities'
    )

    day_of_week = models.CharField(
        choices=DayOfWeek.choices,
        max_length=10
    )

    start_time = models.TimeField()
    end_time = models.TimeField()

    effective_from = models.DateField()
    effective_until = models.DateField(null=True, blank=True)

    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return (
            f"{self.doctor.full_name} - "
            f"{self.get_day_of_week_display()}"
        )


class DoctorUnavailability(models.Model):
    doctor = models.ForeignKey(
        Doctor,
        on_delete=models.PROTECT,
        related_name='unavailabilities'
    )

    start_date = models.DateTimeField()
    end_date = models.DateTimeField()
    reason = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return (
            f"{self.doctor.full_name} - "
            f"{self.start_date} to {self.end_date}"
        )


class AppointmentSlot(models.Model):
    doctor = models.ForeignKey(
        Doctor,
        on_delete=models.PROTECT,
        related_name='appointment_slots'
    )

    start_at = models.DateTimeField()
    end_at = models.DateTimeField()

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['doctor', 'start_at'],
                name='unique_doctor_appointment_slot'
            )
        ]

    def clean(self):
        super().clean()

        if self.start_at and self.end_at:
            if self.end_at <= self.start_at:
                raise ValidationError({
                    'end_at': 'End time must be after start time.'
                })

    def __str__(self):
        return f"{self.doctor.full_name} - {self.start_at}"