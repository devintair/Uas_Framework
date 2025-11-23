from django.db import models
from .base import BaseModel
from .patient import Patient


class Appointment(BaseModel):
    """
    Appointment model representing a scheduled clinic visit.
    """
    STATUS_CHOICES = [
        ('Scheduled', 'Scheduled'),
        ('Completed', 'Completed'),
        ('Cancelled', 'Cancelled'),
    ]

    patient = models.ForeignKey(
        Patient,
        on_delete=models.CASCADE,
        related_name='appointments'
    )
    doctor_name = models.CharField(max_length=100)
    date = models.DateField()
    time = models.TimeField()
    status = models.CharField(
        max_length=15,
        choices=STATUS_CHOICES,
        default='Scheduled'
    )
    notes = models.TextField(blank=True)

    class Meta:
        db_table = 'appointments'
        ordering = ['-date', '-time']

    def __str__(self):
        return f"{self.patient.name} - {self.doctor_name} on {self.date} at {self.time}"
