from django.db import models

# Create your models here.
class TaskItem(models.Model):
    title = models.CharField(max_length=50)
    status = models.BooleanField(default=False)