from django.urls import path
from . import views

urlpatterns = [path("", views.home, name="home")] + [
    path(f"{n}/", getattr(views, n), name=n)
    for n in ["rooms", "safari", "dining", "gallery", "contact", "booking",
              "summary", "payment", "confirmation"]
]