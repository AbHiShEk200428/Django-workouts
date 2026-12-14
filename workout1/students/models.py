from django.db import models

# Create your models here.

from django.db import models


class Students(models.Model):
    name = models.CharField(max_length=100)
    department = models.CharField(max_length=100)
    marks = models.IntegerField()
    grade= models.CharField(max_length=2, blank=True, null=True)