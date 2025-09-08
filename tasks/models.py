from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class Task(models.Model):
    #Represents a task that The user needs to complete
    user = models.ForeignKey(
        User, 
        on_delete=models.CASCADE,
        related_name='tasks',
        help_text="The user who owns this task."
    )
    title = models.CharField(
        max_length=200,
        help_text="A brief description of the task."
    )
    completed = models.BooleanField(
        default=False,
        help_text="Whether the task has been completed."
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        help_text="When the task was created."
    )

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Task'
        verbose_name_plural = 'Tasks'

    def __str__(self):
        return self.title
    
    def is_recent(self):
        # Check if the task was created within the last 24 hours.
        return (timezone.now() - self.created_at).days < 1

class Note(models.Model):
    """A note with text content and an optional image, associated with a user."""
    user = models.ForeignKey(
        User, 
        on_delete=models.CASCADE,
        related_name='notes',
        help_text="The user who owns this note."
    )
    content = models.TextField(
        help_text="The text content of the note."
    )
    image = models.ImageField(
        upload_to='notes_images/',
        blank=True, 
        null=True,
        help_text="An optional image to attach to the note."
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        help_text="When the note was created."
    )

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Note'
        verbose_name_plural = 'Notes'

    def __str__(self):
        """Return a truncated version of the note content for display."""
        if len(self.content) <= 50:
            return self.content
        return f"{self.content[:47]}..."
