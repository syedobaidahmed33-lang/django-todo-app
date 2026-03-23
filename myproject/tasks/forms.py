"""
Form definitions for the tasks app.
"""

from django import forms


# This form class defines the fields for adding a new task
class NewTaskForm(forms.Form):
    title = forms.CharField(
        label='Task',
        max_length=200,
        widget=forms.TextInput(attrs={
            'placeholder': 'What do you need to do?',
            'autofocus': True,
        })
    )
    priority = forms.ChoiceField(
        label='Priority',
        choices=[
            ('low', 'Low'),
            ('medium', 'Medium'),
            ('high', 'High'),
        ]
    )
