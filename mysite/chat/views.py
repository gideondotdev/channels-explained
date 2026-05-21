from django.shortcuts import render
from .models import *
from django.db.models import Q

def index(request):
    return render(request, "chat/index.html")


def search(request):
    query = request.GET.get("q", "")
    room = Room.objects.none()

    if query:
        room = Room.objects.filter(
            room_user__istartswith=query
        )[:20]
 
    # AJAX/live search request
    if request.headers.get("X-Requested-With") == "XMLHttpRequest":
        return render(request, "chat/search_results.html", {
            "room": room
        })

    # First page load
    return render(request, "chat/search.html", {
        "room": room
    })


def room(request, room_name): 
    return render(request, "chat/room.html", {"room_name": room_name})




def private_chat(request):
    return render(request, 'chat/private_chat.html')
    


