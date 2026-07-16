from django import forms
from .models import Task, Profile
from django.contrib.auth.forms import UserCreationForm

class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['title', 'description', 'completed']
        
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control', 
                'placeholder': 'Enter task title'
            }),
            
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Enter task description'
            }),
            
            'completed': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            }),
        }
        
class RegisterForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        feilds = UserCreationForm.Meta.fields + ('email', )

class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['bio']
        
        widgets = {
            'bio': forms.Textarea(
                attrs={
                'rows': 4,
                'placeholder': 'Tell us about yourself...',
                'class': 'form-control',
            })
        }
        labels = {
            'bio': 'Your Bio'
        }