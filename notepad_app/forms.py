from django import forms
from .models import Note

class NoteForm(forms.ModelForm):

    class Meta:

        model = Note
        fields = ['title', 'description']

        labels = {
            'title':'',
            'description':''
        }

        widgets = {
                'title':forms.TextInput(attrs={
                    'class':"form-control",
                    'style':'width:200px; text-align:center; display:block;',
                    'placeholder':'title'
                }),
                'description':forms.Textarea(attrs={
                    'style':'width:100%; height:440px; display:block; overflow-y:scroll; scrollbar-width:none;',
                    'placeholder':'write your thoughts'
                })
            }