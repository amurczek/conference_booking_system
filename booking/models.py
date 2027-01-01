from django.db import models

# Create your models here.
class Equipment(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class MeetingRoom(models.Model):
    name = models.CharField(max_length=100)
    area = models.DecimalField(max_digits=10, decimal_places=2)
    capacity = models.PositiveIntegerField()
    equipment = models.ManyToManyField(Equipment, blank=True)

    def __str__(self):
        return self.name



