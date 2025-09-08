from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from .models import Task, Note
from .forms import TaskForm, NoteForm

@login_required
def task_list(request):
    # Display user tasks and notes on main dashboard.
    tasks = Task.objects.filter(user=request.user).order_by('-created_at')
    notes = Note.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'tasks/task_list.html', {'tasks': tasks, 'notes': notes})

@login_required
def task_create(request):
    # Handle creation of a new task for the user that is logged in.
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.user = request.user
            task.save()
            messages.success(request, "Task created successfully!")
            return redirect('task_list')
    else:
        form = TaskForm()
    return render(request, 'tasks/task_form.html', {'form': form})

@login_required
def task_edit(request, pk):
    # Allows users to edit their existing tasks.
    task = get_object_or_404(Task, pk=pk, user=request.user)
    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            messages.success(request, "Task updated successfully!")
            return redirect('task_list')
    else:
        form = TaskForm(instance=task)
    return render(request, 'tasks/task_form.html', {'form': form})

@login_required
def task_delete(request, pk):
    # Handles deletion of user task after confirmation.
    task = get_object_or_404(Task, pk=pk, user=request.user)
    if request.method == 'POST':
        task.delete()
        messages.success(request, "Task deleted successfully!")
        return redirect('task_list')
    return render(request, 'tasks/task_confirm_delete.html', {'object': task})

@login_required
def task_complete(request, pk):
    """Toggle task completion status (only via POST)."""
    task = get_object_or_404(Task, pk=pk, user=request.user)
    if request.method != 'POST':
        messages.error(request, "Invalid request method.")
        return redirect('task_list')
    task.completed = not task.completed
    task.save()
    status = "completed" if task.completed else "marked as active"
    messages.success(request, f"Task {status} successfully!")
    return redirect('task_list')

@login_required
def note_create(request):
    """for creating a new note with optional image attachment."""
    if request.method == 'POST':
        form = NoteForm(request.POST, request.FILES)
        if form.is_valid():
            note = form.save(commit=False)
            note.user = request.user
            note.save()
            messages.success(request, "Note created successfully!")
            return redirect('task_list')
    else:
        form = NoteForm()
    return render(request, 'tasks/note_form.html', {'form': form})

@login_required
def note_delete(request, pk):
    """to delete a user's note (after confirmation)"""
    note = get_object_or_404(Note, pk=pk, user=request.user)
    if request.method == 'POST':
        note.delete()
        messages.success(request, "Note deleted successfully!")
        return redirect('task_list')
    return render(request, 'tasks/note_confirm_delete.html', {'object': note})

def signup(request):
    """Register new user using Django's in-built user model."""
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, "Account created successfully! You can now log in.")
            return redirect('login')
        else:
            messages.error(request, "There was a problem with your registration. Please correct the errors below.")
    else:
        form = UserCreationForm()
    return render(request, 'registration/signup.html', {'form': form})
