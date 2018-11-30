# -*- coding: utf-8 -*-
from __future__ import unicode_literals

from django.contrib.auth.models import User
from django.db import models

# Create your models here.

class Reservation(models.Model):
    name = models.ForeignKey(User, null = False, related_name = 'name')
    service = models.CharField(max_length = 200)
    start_time = models.DateTimeField(null = False)
    end_time = models.DateTimeField(null = False)

class Available(models.Model):
    key = models.IntegerField()

class Timestamp(models.Model):
    name = models.CharField(max_length = 200)
    service = models.CharField(max_length = 200)
    start_time = models.CharField(null = False, max_length = 2000)
    end_time = models.CharField(null = False, max_length = 2000)
