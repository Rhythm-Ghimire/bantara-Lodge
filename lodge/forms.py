from django import forms
from django.utils import timezone
from .data import ROOMS
from .models import Booking

class BookingForm(forms.ModelForm):
    room = forms.ChoiceField(choices=[(k, f"{r['name']} (NPR {r['price']}/night)") for k, r in ROOMS.items()])
    guests = forms.IntegerField(min_value=1)

    class Meta:
        model = Booking
        exclude = ["total"]
        widgets = {"check_in": forms.DateInput(attrs={"type": "date"}),
                   "check_out": forms.DateInput(attrs={"type": "date"})}

    def clean(self):
        data = super().clean()
        start, end = data.get("check_in"), data.get("check_out")
        room, guests = ROOMS.get(data.get("room")), data.get("guests")
        if start and start < timezone.localdate():
            self.add_error("check_in", "Choose today or a later date.")
        if start and end and end <= start:
            self.add_error("check_out", "Check-out must be after check-in.")
        if room and guests and guests > room["guests"]:
            self.add_error("guests", f"This room holds up to {room['guests']} guests.")
        return data
