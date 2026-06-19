from django.db import models
from recruiters.models import Company

class Job(models.Model):
    STATUS_CHOICES = (
        ('open',   'Open'),
        ('closed', 'Closed'),
    )
    company         = models.ForeignKey(Company, on_delete=models.CASCADE, related_name='jobs')
    title           = models.CharField(max_length=200)
    description     = models.TextField()
    required_skills = models.TextField()
    location        = models.CharField(max_length=100, blank=True)
    salary          = models.CharField(max_length=100, blank=True)
    status          = models.CharField(max_length=10, choices=STATUS_CHOICES, default='open')
    created_at      = models.DateTimeField(auto_now_add=True)

    def required_skills_list(self):
        return [s.strip().lower() for s in self.required_skills.split(',') if s.strip()]

    def __str__(self):
        return f"{self.title} at {self.company.name}"