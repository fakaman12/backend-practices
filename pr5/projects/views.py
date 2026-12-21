from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.core.exceptions import PermissionDenied
from django.http import JsonResponse
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from django.db import transaction
from django.views.decorators.csrf import ensure_csrf_cookie
from .models import Project
from .forms import ProjectForm


@ensure_csrf_cookie
def listing(request, favorites=False):
    qs = Project.objects.select_related("owner").prefetch_related("participants")
    if favorites:
        qs = qs.filter(favorites=request.user)
    if skill := request.GET.get("skill"):
        qs = qs.filter(skills__name__iexact=skill)
    template = "favorite_projects" if favorites else "project_list"
    return render(
        request,
        "projects/" + template + ".html",
        dict(projects=qs, page_obj=Paginator(qs, 12).get_page(request.GET.get("page"))),
    )


@ensure_csrf_cookie
def detail(request, pk):
    p = get_object_or_404(Project, pk=pk)
    return render(
        request,
        "projects/project-details.html",
        dict(
            project=p,
            participants=p.participants.all(),
            is_participant=p.participants.filter(pk=request.user.pk).exists(),
        ),
    )


@login_required
@transaction.atomic
def edit(request, pk=None):
    p = get_object_or_404(Project, pk=pk) if pk else Project(owner=request.user)
    if p.owner != request.user:
        raise PermissionDenied
    form = ProjectForm(request.POST if request.method == "POST" else None, instance=p)
    if form.is_valid():
        form.save()
        p.participants.add(request.user)
        return redirect(f"/projects/{p.pk}/")
    return render(
        request, "projects/create-project.html", dict(form=form, is_edit=bool(pk))
    )


@login_required
@require_POST
@transaction.atomic
def toggle(request, pk, action):
    p = get_object_or_404(Project.objects.select_for_update(), pk=pk)
    u = request.user
    if action == "complete":
        if u != p.owner:
            raise PermissionDenied
        p.status = "closed"
        p.save(update_fields=["status"])
        return JsonResponse(dict(status="ok"))
    favorite = action in ("favorite", "toggle-favorite")
    if not favorite and (u == p.owner or p.status != "open"):
        raise PermissionDenied
    members = p.favorites if favorite else p.participants
    added = not members.filter(pk=u.pk).exists()
    if added:
        members.add(u)
    else:
        members.remove(u)
    return JsonResponse(
        {"status": "ok", "favorited" if favorite else "participant": added}
    )
