from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import Task, Profile
from .forms import TaskForm, RegisterForm, ProfileForm


@login_required
def home(request):
    search_query = request.GET.get("search", "")

    # Show only the logged-in user's tasks
    all_tasks = Task.objects.filter(user=request.user)

    total_tasks = all_tasks.count()
    completed_tasks = all_tasks.filter(completed=True).count()
    pending_tasks = all_tasks.filter(completed=False).count()

    progress = (completed_tasks / total_tasks * 100) if total_tasks else 0

    if search_query:
        tasks = all_tasks.filter(
            Q(title__icontains=search_query) |
            Q(description__icontains=search_query)
        )
    else:
        tasks = all_tasks

    context = {
        "tasks": tasks,
        "total_tasks": total_tasks,
        "completed_tasks": completed_tasks,
        "pending_tasks": pending_tasks,
        "progress": progress,
    }

    return render(request, "home.html", context)


@login_required
def profile_view(request):
    profile, created = Profile.objects.get_or_create(user=request.user)

    return render(
        request,
        "profile.html",
        {
            "profile": profile,
            "created": created,
        },
    )


@login_required
def edit_profile_view(request):
    profile, created = Profile.objects.get_or_create(user=request.user)

    if request.method == "POST":
        form = ProfileForm(request.POST, instance=profile)

        if form.is_valid():
            form.save()
            messages.success(request, "Profile updated successfully.")
            return redirect("profile_view")

    else:
        form = ProfileForm(instance=profile)

    return render(
        request,
        "edit_profile.html",
        {"form": form},
    )


@login_required
def create(request):

    if request.method == "POST":

        form = TaskForm(request.POST)

        if form.is_valid():

            # Don't save immediately
            task = form.save(commit=False)

            # Assign the logged-in user
            task.user = request.user

            # Save to database
            task.save()

            messages.success(request, "Task created successfully.")

            return redirect("home")

    else:

        form = TaskForm()

    return render(
        request,
        "create.html",
        {"form": form},
    )


@login_required
def update(request, id):

    # User can only edit their own task
    task = get_object_or_404(Task, id=id, user=request.user)

    if request.method == "POST":

        form = TaskForm(request.POST, instance=task)

        if form.is_valid():

            form.save()

            messages.success(request, "Task updated successfully.")

            return redirect("home")

    else:

        form = TaskForm(instance=task)

    return render(
        request,
        "update.html",
        {
            "form": form,
            "task": task,
        },
    )


@login_required
def delete(request, id):

    # User can only delete their own task
    task = get_object_or_404(Task, id=id, user=request.user)

    if request.method == "POST":

        task.delete()

        messages.success(request, "Task deleted.")

        return redirect("home")

    return render(
        request,
        "delete.html",
        {"task": task},
    )


def register_view(request):

    if request.method == "POST":

        form = RegisterForm(request.POST)

        if form.is_valid():

            user = form.save()

            login(request, user)

            messages.success(request, "Registration successful!")

            return redirect("home")

    else:

        form = RegisterForm()

    return render(
        request,
        "register.html",
        {"form": form},
    )


def login_view(request):

    if request.user.is_authenticated:
        return redirect("home")

    if request.method == "POST":

        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():

            login(request, form.get_user())

            messages.success(request, "Welcome back!")

            return redirect("home")

    else:

        form = AuthenticationForm()

    return render(
        request,
        "login.html",
        {"form": form},
    )


@login_required
def logout_view(request):

    logout(request)

    messages.success(request, "Logged out successfully.")

    return redirect("login_view")