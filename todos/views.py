from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required

from .models import Task
from .forms import Taskforms


# ---------------------------
# Authentication
# ---------------------------

def login_view(request):
    if request.method == "POST":
        user = authenticate(
            username=request.POST.get("username"),
            password=request.POST.get("password")
        )

        if user is not None:
            login(request, user)
            return redirect("home")

    return render(request, "login.html")


def logout_view(request):
    logout(request)
    return redirect("home")


# ---------------------------
# Home Page
# ---------------------------

def home(request):
    tasks = Task.objects.all()
    return render(request, "home.html", {"tasks": tasks})


# ---------------------------
# Create Task
# ---------------------------

def create(request):
    if request.method == "POST":
        form = Taskforms(request.POST)

        if form.is_valid():
            form.save()
            return redirect("home")

    else:
        form = Taskforms()

    return render(request, "create.html", {"form": form})


# ---------------------------
# About Page
# ---------------------------

def about(request):
    context = {
        "name": "Asa",
        "country": "Sweden",
        "age": 55,
        "bio": "Learning Python and Django, one project at a time.",
        "currently_learning": "Django views, templates, and context variables",
    }

    return render(request, "about.html", context)


# ---------------------------
# Dashboard
# ---------------------------

@login_required
def dashboard(request):
    active_projects = [
        {
            "name": "RewardsData Cleaning",
            "status": "In Progress",
            "detail": "Steps 10–13 remaining",
        },
        {
            "name": "Banking App",
            "status": "Debugging",
            "detail": "Fixed self-reference and mutable default bugs",
        },
        {
            "name": "Django Site",
            "status": "Building",
            "detail": "Views and templates completed",
        },
    ]

    recent_activity = [
        "Completed RewardsData cleanup",
        "Fixed Banking App bugs",
        "Created futuristic betting dashboard",
        "Integrated Tailwind CSS",
        "Improved glassmorphism UI",
        "Added responsive layout",
        "Optimized Django templates",
    ]

    context = {
        "user_name": request.user.username,
        "projects": len(active_projects),
        "tasks_done": 12,
        "tasks_pending": 3,
        "recent_activity": recent_activity,
        "active_projects": active_projects,
    }

    return render(request, "dashboard.html", context)


# ---------------------------
# Fine Page
# ---------------------------

def fine(request):
    return render(request, "fine.html")