from django import forms
from .models import Task, Note

class TaskForm(forms.ModelForm):
    """Form to create and edit tasks."""
    title = forms.CharField(
        max_length=200,
        widget=forms.TextInput(attrs={
            'class': 'w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-blue-500',
            'placeholder': 'What do you need to do?'
        }),
        help_text="Enter a clear & specific task description."
    )
    
    class Meta:
        model = Task
        fields = ['title']

class NoteForm(forms.ModelForm):
    """Form to create and edit notes (with optional add image)."""
    content = forms.CharField(
        widget=forms.Textarea(attrs={
            'class': 'w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-yellow-500 focus:border-yellow-500',
            'placeholder': 'Write your thoughts, ideas, or reminders here...',
            'rows': 4
        }),
        help_text="Enter the content of your note."
    )
    
    image = forms.ImageField(
        required=False,
        widget=forms.FileInput(attrs={
            'class': 'w-full text-sm text-gray-500 file:mr-4 file:py-2 file:px-4 file:rounded-md file:border-0 file:text-sm file:font-semibold file:bg-yellow-50 file:text-yellow-700 hover:file:bg-yellow-100',
            'accept': 'image/*'
        }),
        help_text="Optionally upload an image to accompany your note."
    )
    
    class Meta:
        model = Note
        fields = ['content', 'image']
