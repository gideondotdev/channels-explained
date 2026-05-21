import json
from channels.generic.websocket import AsyncWebsocketConsumer


class ChatConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.room_group_name = self.scope["url_route"]["kwargs"]["room_name"]
        # "roon_name" will be the keyword args to be used in views.py, urls.py and frontend of browser hence its naming convention must be conserved.

        # Join room group
        await self.channel_layer.group_add(self.room_group_name, self.channel_name)
        await self.accept()
       

    async def disconnect(self, close_code):
        # Leave room group
        await self.channel_layer.group_discard(self.room_group_name, self.channel_name)
        
        


    # CERTAIN THINGS TO CONSIDER:

    # recieve is an inbuilt channel function that should not have its naming convention customized in anyway, it's function is to receive and send data from frontend and backend and viceversa respectively
    # text_data is an inbuilt receive() argument that has the functionality to listen $ extract JSON DATA from socket.send(JSON.stringify({...}) which comes from the frontend
                
    #get raw data from browser ie text data = json data eg:{"message":"hello"}-->json.
    #So from: socket.send(JSON.stringify({ message: messageInput.value })); "message" = message ie the key value pair & "hello" = messageInput.value ie the sent message
    async def receive(self, text_data):#_____AKA_MESSAGE_IN______

        #convert JSON data to python dictionary eg:{'message':'hello'}-->python
        data = json.loads(text_data)

        # Only extract the message by using the keyvalue pair of python dictionay ie message.
        # NOTE: the JSON and python key value pairs must be the same
        message = data["message"]


        # Send message to chat room
        await self.channel_layer.group_send(

            # Which room?
            self.room_group_name,

            # What should happen?
            {
                "type": "chat_message",
                "message": message,
            }
        )
      
    # Runs after group_send()
    async def chat_message(self, data):#______AKA_MESSAGE_OUT______

        # Get the message
        message = data["message"]

        # Send message back to browser
        await self.send(
            text_data=json.dumps({
                "message": message
            })
        )


