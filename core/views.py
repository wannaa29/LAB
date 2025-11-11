from django.http import request
from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User


def base_view(request):
    context = {"judul": "Wann Base"}
    return render(request, "core/base.html", context)


@login_required
def register_user(request):
    # cek useradmin
    if not request.user.is_superuser:
        return redirect("base_view")

    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("list-user")

    else:
        form = UserCreationForm()

    return render(request, "core/register.html", {"form": form})


@login_required
def list_user(request):
    if not request.user.is_superuser:
        return redirect("base_view")

    users = User.objects.all()

    context = {"users": users}
    return render(request, "core/list_user.html", context)
