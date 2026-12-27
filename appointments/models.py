import uuid

from django.db import models
from django.db.models import Q
from django.core.exceptions import ValidationError
from django.utils import timezone


class Appointment(models.Model):

    class Status(models.TextChoices):
        CONFIRMED = 'CONFIRMED', 'Confirmed'
        COMPLETED = 'COMPLETED', 'Completed'
        CANCELLED = 'CANCELLED', 'Cancelled'
        RESCHEDULE_PENDING = 'RESCHEDULE_PENDING', 'Reschedule Pending'

    patient = models.ForeignKey(
        'accounts.PatientProfile',
        on_delete=models.PROTECT,
        related_name='appointments'
    )

    slot = models.ForeignKey(
        'hospital.AppointmentSlot',
        on_delete=models.PROTECT,
        related_name='appointments'
    )

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.CONFIRMED
    )

    cancellation_reason = models.CharField(
        max_length=100,
        blank=True
    )

    cancellation_remarks = models.TextField(blank=True)

    cancelled_by = models.ForeignKey(
        'accounts.User',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='cancelled_appointments'
    )

    cancelled_at = models.DateTimeField(
        null=True,
        blank=True
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['slot'],
                condition=Q(status__in=[
                    'CONFIRMED',
                    'RESCHEDULE_PENDING'
                ]),
                name='unique_active_appointment_per_slot'
            )
        ]

    def __str__(self):
        return (
            f"{self.patient.user.email} - "
            f"{self.slot.doctor.full_name} - "
            f"{self.slot.start_at}"
        )


class RescheduleRequest(models.Model):

    appointment = models.ForeignKey(
        Appointment,
        on_delete=models.PROTECT,
        related_name='reschedule_requests'
    )

    reason = models.TextField()
    reason_remarks = models.TextField(blank=True)

    response_deadline = models.DateTimeField()

    proposed_slot = models.ForeignKey(
        'hospital.AppointmentSlot',
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name='proposed_reschedule_requests'
    )

    class Status(models.TextChoices):
        PENDING = 'PENDING', 'Pending'
        ACCEPTED = 'ACCEPTED', 'Accepted'
        REJECTED = 'REJECTED', 'Rejected'
        EXPIRED = 'EXPIRED', 'Expired'

    status = models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.PENDING
    )

    rejection_reason = models.TextField(blank=True)

    created_by = models.ForeignKey(
        'accounts.User',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='created_reschedule_requests'
    )

    responded_at = models.DateTimeField(
        null=True,
        blank=True
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return (
            f"{self.appointment.patient.user.email} - "
            f"{self.appointment.slot.doctor.full_name} - "
            f"{self.status}"
        )

    def clean(self):
        super().clean()

        if (
            self._state.adding
            and self.response_deadline
            and self.response_deadline <= timezone.now()
        ):
            raise ValidationError({
                'response_deadline':
                    'Response deadline must be in the future.'
            })


class AppointmentHistory(models.Model):

    class Action(models.TextChoices):
        BOOKED = 'BOOKED', 'Booked'
        RESCHEDULE_REQUESTED = (
            'RESCHEDULE_REQUESTED',
            'Reschedule Requested'
        )
        RESCHEDULED = 'RESCHEDULED', 'Rescheduled'
        CANCELLED = 'CANCELLED', 'Cancelled'
        COMPLETED = 'COMPLETED', 'Completed'

    appointment = models.ForeignKey(
        Appointment,
        on_delete=models.PROTECT,
        related_name='history'
    )

    changed_by = models.ForeignKey(
        'accounts.User',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='changed_appointments'
    )

    action = models.CharField(
        max_length=30,
        choices=Action.choices
    )

    previous_status = models.CharField(
        max_length=20,
        choices=Appointment.Status.choices,
        null=True,
        blank=True
    )

    new_status = models.CharField(
        max_length=20,
        choices=Appointment.Status.choices
    )

    previous_doctor = models.ForeignKey(
        'hospital.Doctor',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='previous_appointment_histories'
    )

    new_doctor = models.ForeignKey(
        'hospital.Doctor',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='new_appointment_histories'
    )

    previous_start_at = models.DateTimeField(
        null=True,
        blank=True
    )

    new_start_at = models.DateTimeField()

    previous_end_at = models.DateTimeField(
        null=True,
        blank=True
    )

    new_end_at = models.DateTimeField()

    reason = models.TextField(blank=True)
    remarks = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return (
            f"Appointment {self.appointment_id} - "
            f"{self.action} - "
            f"{self.created_at}"
        )


class NotificationOutbox(models.Model):

    class EventType(models.TextChoices):
        APPOINTMENT_BOOKED = (
            'APPOINTMENT_BOOKED',
            'Appointment Booked'
        )
        APPOINTMENT_CANCELLED = (
            'APPOINTMENT_CANCELLED',
            'Appointment Cancelled'
        )
        RESCHEDULE_REQUESTED = (
            'RESCHEDULE_REQUESTED',
            'Reschedule Requested'
        )
        APPOINTMENT_RESCHEDULED = (
            'APPOINTMENT_RESCHEDULED',
            'Appointment Rescheduled'
        )
        APPOINTMENT_REMINDER = (
            'APPOINTMENT_REMINDER',
            'Appointment Reminder'
        )

    class Status(models.TextChoices):
        PENDING = 'PENDING', 'Pending'
        PROCESSING = 'PROCESSING', 'Processing'
        SENT = 'SENT', 'Sent'
        FAILED = 'FAILED', 'Failed'

    event_id = models.UUIDField(
        default=uuid.uuid4,
        unique=True,
        editable=False
    )

    event_type = models.CharField(
        max_length=50,
        choices=EventType.choices
    )

    aggregate_id = models.CharField(max_length=100)
    payload = models.JSONField()

    status = models.CharField(
        max_length=15,
        choices=Status.choices,
        default=Status.PENDING
    )

    retry_count = models.PositiveIntegerField(default=0)
    next_attempt_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    processed_at = models.DateTimeField(null=True, blank=True)
    last_error = models.TextField(blank=True)

    def __str__(self):
        return (
            f"{self.event_type} - "
            f"Appointment {self.aggregate_id} - "
            f"{self.status}"
        )