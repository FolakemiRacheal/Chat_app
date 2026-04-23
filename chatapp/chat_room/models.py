from django.db import models

# Create your models here.
class Room(models.Models):
    room_name = models.CharField(max_length=255)

    def __str__(self):
        return self.room_name


class Message(models.Models):
    room = models.ForeignKey(Room, on_delete=models.CASCADE)
    handle = models.CharField(max_length=255)
    message = models.TextField()
    date_added = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.room