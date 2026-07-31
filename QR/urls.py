from django.urls import path
from . import views

urlpatterns = [
    path("", views.carte_visite, name="carte_visite"),
    path("vcard/", views.telecharger_contact, name="telecharger_contact"),
]