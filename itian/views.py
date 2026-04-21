"""
Function-based views for Trainee CRUD.

Each view is small: load data (or 404), branch on GET vs POST, render or redirect.
"""

from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView

from .forms import TraineeForm
from .models import Trainee


class TraineeListView(ListView):
    model = Trainee
    template_name = "trainee/list.html"
    context_object_name = "trainees"
    queryset = Trainee.objects.select_related("course").order_by("-id")


def trainee_detail(request, pk):
    """GET: one trainee by primary key."""
    trainee = get_object_or_404(Trainee.objects.select_related("course"), pk=pk)
    return render(request, "trainee/trainee_detail.html", {"trainee": trainee})


class TraineeCreateView(CreateView):
    model = Trainee
    form_class = TraineeForm
    template_name = "trainee/add.html"
    success_url = reverse_lazy("trainee_list")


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
