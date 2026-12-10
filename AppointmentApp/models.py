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

    doctor = models.ForeignKey('AccountApp.Doctor',on_delete=models.CASCADE,related_name='appointments')
    patient = models.ForeignKey('AccountApp.Patient',on_delete=models.CASCADE,related_name='appointments')
    appointment_date = models.DateTimeField(blank=False)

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
        if not self.appointment_date:
            return
        # Ne vérifier la date que pour un nouveau rendez-vous
        # ou si la date d'un rendez-vous existant a été modifiée.
        date_changed = self._state.adding or not (
            Appointment.objects.filter(
                pk=self.pk,
                appointment_date=self.appointment_date,
            ).exists()
        )
        if date_changed and self.appointment_date <= timezone.now():
            raise ValidationError(
                {'appointment_date': "La date doit être postérieure à la date d'aujourd'hui."}
            )

    class Meta:
        ordering = ['appointment_date']
        constraints = [
            models.UniqueConstraint(
                fields=['doctor', 'appointment_date'],
                name='unique_doctor_appointment_date',
                                                                                                                                               
            )
        ]

