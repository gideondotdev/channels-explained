from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Room(models.Model):
    room_name = models.CharField(max_length=255)
    room_user = models.ManyToManyField(User)

    def __str__(self):
        return self.room_name


class Messages(models.Model):
    writer = models.ForeignKey(User,on_delete = models.CASCADE)
    messages = models.TextField()
    
    
    def __str__(self):
        return self.messages



# ManyToManyFields do not possess an on_delete kwarg