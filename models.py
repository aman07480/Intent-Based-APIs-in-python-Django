# models.py
from django.db import models

class IntentLog(models.Model):
    intent = models.CharField(max_length=100)
    payload = models.JSONField()
    executed_at = models.DateTimeField(auto_now_add=True)
