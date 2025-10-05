from django.db import models
from users.models import Patient

class MedicalRecord(models.Model):  # Represents the medical records of patients
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='medical_records')
    date = models.DateField()
    diagnosis = models.TextField()
    treatment = models.TextField()
    notes = models.TextField(blank=True, null=True)

    def __str__(self):
        return f'Record for {self.patient.first_name} {self.patient.last_name} on {self.date}'