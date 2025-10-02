from django.db import models

class ToDo(models.Model):
    # done=models.BooleanField()
    task=models.CharField(max_length=300)