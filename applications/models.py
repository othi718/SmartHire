from django.db import models
from candidates.models import CandidateProfile
from jobs.models import Job

class Application(models.Model):
    STATUS_CHOICES = (
        ('pending',     'Pending'),
        ('reviewed',    'Reviewed'),
        ('shortlisted', 'Shortlisted'),
        ('rejected',    'Rejected'),
    )
    candidate   = models.ForeignKey(CandidateProfile, on_delete=models.CASCADE)
    job         = models.ForeignKey(Job, on_delete=models.CASCADE)
    match_score = models.FloatField(default=0.0)
    status      = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    applied_at  = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('candidate', 'job')

    def __str__(self):
        return f"{self.candidate.user.email} → {self.job.title} ({self.match_score}%)"
