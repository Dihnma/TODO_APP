from django.shortcuts import render, redirect
# from django.http import HttpResponse
from django.shortcuts import get_object_or_404
from .models import Task
from .forms import TaskForm

def home(request):
    tasks = Task.objects.all()
    return render(request, 'home.html', {'tasks': tasks})

def create_task(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('home')
        
    else:
        form = TaskForm()
    
    return render(request, 'create.html', {'form': form})


def update_task(request, pk):
    task = get_object_or_404(Task, pk=pk)

    if request.method == "POST":
        form = TaskForm(request.POST, instance=task)

        if form.is_valid():
            form.save()
            return redirect("home")

    else:
        form = TaskForm(instance=task)

    return render(request, "create.html", {"form": form})


def delete_task(request, pk):
    task = get_object_or_404(Task, pk=pk)

    if request.method == "POST":
        task.delete()
        return redirect("home")

    return render(request, "delete.html", {"task": task})

def view_task(request, pk):
    task = get_object_or_404(Task, pk=pk)
    return render(request, "view_task.html", {"task": task})