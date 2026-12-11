from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Card(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='cards')
    text = models.CharField(max_length=255)
    translation = models.CharField(max_length=255)
    
    def __str__(self):
        return f"{self.text} - {self.translation}"