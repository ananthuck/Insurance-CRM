from django.db import models
from django.contrib.auth.models import User


# Create your models here.

class Agent(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True)
    age = models.IntegerField()
    phone_number = models.CharField(max_length=255)
    image = models.FileField(upload_to='', null=True)

class Campaign(models.Model):
    name = models.CharField(max_length=255)
    period = models.IntegerField()
    startdate = models.DateField()
    agent = models.ForeignKey(Agent, on_delete=models.CASCADE)
    location = models.CharField(max_length=255, null=True)

class Client(models.Model):
    name = models.CharField(max_length=255)
    address = models.CharField(max_length=255)
    age = models.IntegerField()
    campaign = models.ForeignKey(Campaign, on_delete=models.CASCADE, null=True)
    agent = models.ForeignKey(Agent, on_delete=models.CASCADE, null=True)