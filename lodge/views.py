from django.shortcuts import redirect, render
from django.utils import timezone
from .data import MENU, ROOMS, SAFARIS
from .forms import DetailsForm, RoomForm, SafariForm
from .models import Order

def page(template, **context):
    return lambda request: render(request, template, context)

home = page("home.html")
gallery = page("gallery.html", photos=range(1, 7))
contact = page("contact.html")

def add(request, text, total):
    request.session["cart"] = request.session.get("cart", []) + [{"text": text, "total": total}]

def booking(request):
    return redirect("rooms")

def rooms(request):
    error = ""
    if request.method == "POST":
        room, form = ROOMS.get(request.POST.get("key")), RoomForm(request.POST)
        if room and form.is_valid():
            d = form.cleaned_data
            nights = (d["check_out"] - d["check_in"]).days
            if d["check_in"] >= timezone.localdate() and nights > 0 and d["guests"] <= room["guests"]:
                add(request, f"{room['name']}, {d['check_in']} to {d['check_out']}, guests: {d['guests']}",
                    nights * room["price"])
                return redirect("summary")
        error = "Check your dates and number of guests."
    return render(request, "rooms.html",
                  {"rooms": ROOMS, "error": error, "today": timezone.localdate().isoformat()})

def safari(request):
    error = ""
    if request.method == "POST":
        trip, form = SAFARIS.get(request.POST.get("key")), SafariForm(request.POST)
        if trip and form.is_valid():
            d = form.cleaned_data
            if d["date"] >= timezone.localdate():
                add(request, f"{trip['name']} on {d['date']}, people: {d['people']}",
                    d["people"] * trip["price"])
                return redirect("summary")
        error = "Check the date and number of people."
    return render(request, "safari.html",
                  {"safaris": SAFARIS, "error": error, "today": timezone.localdate().isoformat()})

def dining(request):
    error = ""
    if request.method == "POST":
        picked = False
        for key, dish in MENU.items():
            value = request.POST.get(key, "")
            qty = min(int(value), 20) if value.isdecimal() else 0
            if qty:
                add(request, f"{qty} x {dish['name']}", qty * dish["price"])
                picked = True
        if picked:
            return redirect("summary")
        error = "Choose at least one dish."
    return render(request, "dining.html", {"menu": MENU, "error": error})

def summary(request):
    cart = request.session.get("cart", [])
    if request.method == "POST" and "remove" in request.POST:
        i = request.POST["remove"]
        if i.isdecimal() and int(i) < len(cart):
            cart.pop(int(i))
            request.session["cart"] = cart
        return redirect("summary")
    form = DetailsForm(request.POST or None, initial=request.session.get("details"))
    if cart and form.is_valid():
        request.session["details"] = form.cleaned_data
        return redirect("payment")
    return render(request, "summary.html",
                  {"cart": cart, "form": form, "total": sum(x["total"] for x in cart)})

def payment(request):
    cart, details = request.session.get("cart"), request.session.get("details")
    if not cart or not details:
        return redirect("summary")
    total = sum(x["total"] for x in cart)
    if request.method == "POST":
        order = Order.objects.create(items="\n".join(x["text"] for x in cart), total=total, **details)
        del request.session["cart"]
        request.session["order_id"] = order.id
        return redirect("confirmation")
    return render(request, "payment.html", {"total": total, "details": details})

def confirmation(request):
    order = Order.objects.filter(id=request.session.get("order_id")).first()
    if not order:
        return redirect("summary")
    return render(request, "confirmation.html", {"order": order})