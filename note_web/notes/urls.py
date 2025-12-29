from django.urls import path
from . import views

urlpatterns = [
    path("", views.note_list, name="note_list"),
    path("add/", views.add_note, name="add_note"),
    path("view/<int:note_id>/", views.view_note, name="view_note"),
    path("unlock/<int:note_id>/", views.unlock_note, name="unlock_note"),
]
