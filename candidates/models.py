from django.db import models

from accounts.models import user
class CandidateProfile(models.Model):
    user = models.OneToOneField(user, on_delete=models.CASCADE)
    resume     = models.FileField(upload_to='resumes/', blank=True, null=True)
    skills = models.TextField()
    experience = models.TextField()
    bio = models.TextField(blank=True)
    education  = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    
    def skills_list(self):
        return [s.strip().lower() for s in self.skills.split(',') if s.strip()]

    def __str__(self):
        return f"Profile: {self.user.email}"