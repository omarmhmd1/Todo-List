from django.db import models

class Task(models.Model):
    task = models.TextField(max_length=1000, blank=False, null=False)

    def __str__(self):
        return self.task
