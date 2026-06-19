from django.db import models
from accounts.models import User

class Company(models.Model):
    user        = models.OneToOneField(User, on_delete=models.CASCADE)
    name        = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    website     = models.URLField(blank=True)
    logo        = models.ImageField(upload_to='logos/', blank=True, null=True)
    created_at  = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name