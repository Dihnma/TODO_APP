from django import forms
from .models import Task


class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ["title", "description", "completed"]

        widgets = {
            "title": forms.TextInput(
                attrs={
                    "class": "w-full mt-2 mb-5 p-3 rounded-xl bg-slate-800 border border-slate-600 text-white focus:outline-none focus:ring-2 focus:ring-blue-500",
                    "placeholder": "Enter task title",
                }
            ),

            "description": forms.Textarea(
                attrs={
                    "class": "w-full mt-2 mb-5 p-3 rounded-xl bg-slate-800 border border-slate-600 text-white focus:outline-none focus:ring-2 focus:ring-blue-500",
                    "rows": 5,
                    "placeholder": "Enter task description",
                }
            ),

            "completed": forms.CheckboxInput(
                attrs={
                    "class": "h-5 w-5 text-blue-600 rounded focus:ring-blue-500",
                }
            ),
        }

        labels = {
            "title": "Task Title",
            "description": "Task Description",
            "completed": "Completed",
        }