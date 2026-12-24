from django import forms

class RoomForm(forms.Form):
    check_in = forms.DateField()
    check_out = forms.DateField()
    guests = forms.IntegerField(min_value=1)

class SafariForm(forms.Form):
    date = forms.DateField()
    people = forms.IntegerField(min_value=1, max_value=20)

class DetailsForm(forms.Form):
    name = forms.CharField(label="Full name", max_length=100)
    email = forms.EmailField()
    phone = forms.CharField(max_length=20)