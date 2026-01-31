from django.db import models

class HealthcareResource(models.Model):
    RESOURCE_CHOICES = [
        ('Hospital', 'Hospital'),
        ('Helpline', 'Helpline'),
        ('Telemedicine', 'Telemedicine'),
        ('Vaccination', 'Vaccination Center'),
    ]

    name = models.CharField(max_length=200)
    resource_type = models.CharField(max_length=20, choices=RESOURCE_CHOICES)
    contact = models.CharField(max_length=100)
    location = models.CharField(max_length=100)

    
