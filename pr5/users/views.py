from django.contrib.auth import authenticate, login, logout, update_session_auth_hash
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import PasswordChangeForm
from django.shortcuts import render, redirect, get_object_or_404
from django.core.paginator import Paginator
from .models import User
from .forms import Login, Registration, Profile


def account(request, action):
    u = request.user
    if action == "logout":
        logout(request)
        return redirect("/projects/list/")
    data = request.POST if request.method == "POST" else None
    if action == "register":
        form = Registration(data)
    elif action == "login":
        form = Login(data)
    elif action == "edit_profile":
        form = Profile(data, request.FILES, instance=u)
    else:
        form = PasswordChangeForm(u, data)
    if form.is_valid():
        if action == "register":
            User.objects.create_user(**form.cleaned_data)
            return redirect("/users/login/")
        if action == "login":
            person = authenticate(
                request,
                username=form.cleaned_data["email"].lower(),
                password=form.cleaned_data["password"],
            )
            if person:
                login(request, person)
                return redirect("/projects/list/")
            form.add_error(None, "Неверный имейл или пароль")
        else:
            form.save()
            if action == "change_password":
                update_session_auth_hash(request, u)
            return redirect(f"/users/{u.pk}/")
    return render(request, "users/" + action + ".html", dict(form=form))


def people(request):
    u = request.user
    f = request.GET.get("filter") if u.is_authenticated else None
    fields = {
        "owners-of-favorite-projects": "owned_projects__favorites",
        "owners-of-participating-projects": "owned_projects__participants",
        "interested-in-my-projects": "favorites__owner",
        "participants-of-my-projects": "participated_projects__owner",
    }
    qs = User.objects.order_by("-date_joined")
    if f in fields:
        qs = qs.filter(**{fields[f]: u}).distinct()
    return render(
        request,
        "users/participants.html",
        dict(
            users=qs,
            participants=qs,
            page_obj=Paginator(qs, 12).get_page(request.GET.get("page")),
            active_filter=f,
        ),
    )


def profile(request, pk):
    return render(
        request, "users/user-details.html", {"user": get_object_or_404(User, pk=pk)}
    )
