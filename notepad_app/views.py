from django.shortcuts import render, redirect
from .models import Note
from .forms import NoteForm
from django.views import View

class NoteListView(View):

    def get(self, request):

        context = {
            "notes":Note.objects.all()
        }

        return render(request, 'notes.html', context)

class NoteAddView(View):
    
    def get(self, request):

        context = {
            'note_form':NoteForm()
        }

        return render(request, 'notes_add.html', context)
    
    def post(self, request):

        note_form = NoteForm(request.POST)

        if note_form.is_valid():

            note_form.save()

        return redirect('note_list')
    
class NoteUpdateView(View):

    def get(self, request, id):

        selected_note = Note.objects.get(id = id)

        context = {
            "note_form":NoteForm(instance=selected_note),
            "note":selected_note
        }

        return render(request, 'notes_add.html', context)
    
    def post(self, request, id):

        selected_note = Note.objects.get(id = id)

        note_form = NoteForm(request.POST, instance=selected_note)

        if note_form.is_valid():

            note_form.save()

        return redirect('note_list')
    
class NoteDeleteView(View):

    def get(self, request, id):

        context = {
            "selected_note":Note.objects.get(id = id)
        }

        return render(request, 'notes_delete_confirm.html', context)
    
    def post(self, request, id):

        selected_note = Note.objects.get(id = id)

        selected_note.delete()

        return redirect("note_list")

