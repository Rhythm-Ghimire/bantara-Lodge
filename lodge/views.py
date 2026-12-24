from django.shortcuts import redirect, render
from .data import MENU, ROOMS, SAFARIS
from .forms import BookingForm
from .models import Booking

def page(template, **context):
    return lambda request: render(request, template, context)

home = page("home.html")
rooms = page("rooms.html", rooms=ROOMS)
safari = page("safari.html", safaris=SAFARIS)
dining = page("dining.html", menu=MENU)
gallery = page("gallery.html", photos=range(1, 7))
contact = page("contact.html")

def booking(request):
    form = BookingForm(request.POST or None, initial={"room": request.GET.get("room")})
    if form.is_valid():
        b = form.save(commit=False)
        b.total = ROOMS[b.room]["price"] * (b.check_out - b.check_in).days
        b.save()
        request.session["booking_id"] = b.id
        return redirect("confirmation")
    return render(request, "booking.html", {"form": form})

def confirmation(request):
    b = Booking.objects.filter(id=request.session.get("booking_id")).first()
    if not b:
        return redirect("booking")
    return render(request, "confirmation.html", {"b": b, "room": ROOMS[b.room]})
