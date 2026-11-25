from django.utils import timezone
from django.core.exceptions import ValidationError
from django.core.validators import FileExtensionValidator

from django.db import models


def appointment_date_validator(d):
    if d <= timezone.now():
        raise ValidationError("La date du rendez-vous doit être supérieure à la date actuelle.")


class Appointment(models.Model):

    class Status(models.TextChoices):
        PENDING = 'PENDING', 'En attente'
        CONFIRMED = 'CONFIRMED', 'Confirmé'
        CANCELLED = 'CANCELLED', 'Annulé'
    
    duration_minutes=models.PositiveIntegerField(default=30)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)

    doctor = models.ForeignKey(
        'AccountApp.Doctor',
        on_delete=models.CASCADE
    )
    patient = models.ForeignKey(
        'AccountApp.Patient',
        on_delete=models.CASCADE
    )
    appointment_date = models.DateTimeField()
    reason = models.TextField()
    prescription = models.FileField(
        upload_to='prescriptions/',
        blank=True,
        validators=[FileExtensionValidator(allowed_extensions=['pdf'])]
    )
    status = models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.PENDING
    )

    def clean(self):
        super().clean()
        if self.appointment_date is None:
            return

        if self._state.adding:
            date_changed = True
        else:
            old_date = Appointment.objects.get(pk=self.pk).appointment_date
            date_changed = old_date != self.appointment_date

        if date_changed:
            try:
                appointment_date_validator(self.appointment_date)
            except ValidationError as e:
                raise ValidationError({'appointment_date': e.messages})

    class Meta:
        ordering = ['appointment_date']
        constraints = [
            models.UniqueConstraint(
                fields=['doctor', 'appointment_date'],
                name='unique_doctor_appointment_date',
            )
        ]

