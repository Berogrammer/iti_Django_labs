"""
Function-based views for Trainee CRUD.

Each view is small: load data (or 404), branch on GET vs POST, render or redirect.
"""

from django.shortcuts import get_object_or_404, redirect, render

from .forms import TraineeForm
from .models import Trainee


def trainee_list(request):
    """GET: show all trainees, newest first (change ordering as you like)."""
    trainees = Trainee.objects.select_related("course").order_by("-id")
    return render(request, "trainee/list.html", {"trainees": trainees})


def trainee_detail(request, pk):
    """GET: one trainee by primary key."""
    trainee = get_object_or_404(Trainee.objects.select_related("course"), pk=pk)
    return render(request, "trainee/trainee_detail.html", {"trainee": trainee})


def trainee_add(request):
    """
    GET: empty form.
    POST: validate; on success save and go to list; on failure re-render with errors.
    """
    if request.method == "POST":
        form = TraineeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("trainee_list")
    else:
        form = TraineeForm()
    return render(request, "trainee/add.html", {"form": form})


def trainee_update(request, pk):
    """GET: form filled with current trainee. POST: validate and save, then list."""
    trainee = get_object_or_404(Trainee, pk=pk)
    if request.method == "POST":
        form = TraineeForm(request.POST, instance=trainee)
        if form.is_valid():
            form.save()
            return redirect("trainee_list")
    else:
        form = TraineeForm(instance=trainee)
    return render(request, "trainee/update.html", {"form": form, "trainee": trainee})


def trainee_delete(request, pk):
    """
    GET: confirmation page (no delete yet).
    POST: delete row and redirect to list.
    """
    trainee = get_object_or_404(Trainee, pk=pk)
    if request.method == "POST":
        trainee.delete()
        return redirect("trainee_list")
    return render(request, "trainee/delete.html", {"trainee": trainee})
