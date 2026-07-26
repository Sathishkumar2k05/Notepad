from django.urls import path
from .views import *

urlpatterns = [
    path('', NoteListView.as_view(), name="note_list"),
    path('add/', NoteAddView.as_view(), name = "note_add"),
    path('update/<int:id>/', NoteUpdateView.as_view(), name = "note_update"),
    path('delete/<int:id>/', NoteDeleteView.as_view(), name = 'note_delete'),
]