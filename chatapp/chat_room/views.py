from django.shortcuts import render

# Create your views here.
def CreateRoom(request):
    return render(request, 'index.html')

def Message(request, username, room_name):
    return render(request, "room.html")