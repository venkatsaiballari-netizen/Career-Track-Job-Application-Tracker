from django.db import models
from django.contrib.auth.models import User

# Your JobApplication model goes here...

class Interview(models.Model):
    application = models.ForeignKey(
        'JobApplication',
        on_delete=models.CASCADE,
        related_name='interviews'
    )
    interview_date = models.DateTimeField()
    interview_type = models.CharField(max_length=100, blank=True)
    notes = models.TextField(blank=True)

    def __str__(self):
        return f"{self.application.company_name} Interview"
    

class JobApplication(models.Model):
    STATUS_CHOICES = [
        ('Applied', 'Applied'),
        ('Interview', 'Interview'),
        ('Offer', 'Offer'),
        ('Rejected', 'Rejected'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    company_name = models.CharField(max_length=200)
    job_role = models.CharField(max_length=200)
    location = models.CharField(max_length=200, blank=True)
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default='Applied')
    application_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.company_name} - {self.job_role}"

class Interview(models.Model):
    application = models.ForeignKey(
        JobApplication,
        on_delete=models.CASCADE,
        related_name='interviews'
    )
    interview_date = models.DateTimeField()
    interview_type = models.CharField(max_length=100, blank=True)
    notes = models.TextField(blank=True)

    def __str__(self):
        return f"{self.application.company_name} Interview"

