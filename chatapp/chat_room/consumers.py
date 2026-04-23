#consumer.py is a python class that handle web socket connect to our backend, it defines how applications respond to web sockent event like connecting or disconnecting from the web socket
from json
from channels.generic.websocket import AsyncWebsocketConsumer
from channels.db import database_sync_to_async
from chat_room.models import Room,Message
import json

class ChatConsumer(AsyncWebsocketConsumer):
    async def connect(self):# creating an asynchronous funt and it accept and it accept one thing which is the room_name

        self.room_name = f"room_{self.scope['url_route']['room_name']['kwargs']['room_name']}"
        await self.channel_layer.group_add(self.room_name, self.channel_name)
        await self.accept()


    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(self.room_name, self.channel_name)


    async def receive(self, text_data):
        text_data_json = json.load(text_data)
        message = text_data_json  

        event = {
            'type':'send_message',
            'message':message
        }

        await.self.channel_layer.group_send(self.room_name, event)

    async def send_message(self, event):
        data = event['message']
        await self.create_message(data=data)
        response_data = {
            'sender': data['sender'],
            'message': data['message']
        }
        await self.send(text_data=json.dumps({'message':response_data}))


    @database_sync_to_async
    def create_message(self, data):
        get_room_by_name = Room.objects.get(room_name=data['room_name']) 
        if not Message.objects.filter(message=data['message']).exist():
            new_message = Message(room=get_room_by_name,sender=data['sender'], message=data['message'])
            new_message.save()  