from django.urls import path
from . import views

app_name = "mynotes"

urlpatterns = [
    # Lista de notas: /mynotes/
    path("", views.NoteListView.as_view(), name="note_list"),

    # Detalle de una nota en específico: /mynotes/1/
    path("<int:pk>/", views.NoteDetailView.as_view(), name="note_detail"),

    # Creación de nota: /mynotes/new/
    path("new/", views.NoteCreateView.as_view(), name="note_create"),

    # Edición de nota: /mynotes/1/edit/
    path("<int:pk>/edit/", views.NoteEditView.as_view(), name="note_edit"),

    # Eliminación de nota: /mynotes/1/delete/
    path("<int:pk>/delete/", views.NoteDeleteView.as_view(), name="note_delete"),
]
