
from django.db import models


class Threat(models.Model):
    threat_id = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=100)
    category = models.CharField(max_length=100)
    severity = models.CharField(max_length=20)
    description = models.TextField()
    protection = models.TextField()

    def __str__(self):
        return self.name


class SafetyTip(models.Model):
    tip_id = models.CharField(max_length=20, unique=True)
    title = models.CharField(max_length=150)
    category = models.CharField(max_length=100)
    detail = models.TextField()

    def __str__(self):
        return self.title


class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name
