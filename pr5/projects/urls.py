from django.urls import path, re_path
from django.contrib.auth.decorators import login_required
from django.views.generic import RedirectView
from . import views

urlpatterns = [
    path("", RedirectView.as_view(url="/projects/list/")),
    path("project/list/", views.listing),
    path("projects/list/", views.listing),
    path("projects/favorites/", login_required(views.listing), {"favorites": True}),
    path("projects/create-project/", views.edit),
    path("projects/<int:pk>/", views.detail),
    path("projects/<int:pk>/edit/", views.edit),
    re_path(
        r"^projects/(?P<pk>[0-9]+)/(?P<action>favorite|join|complete|toggle-favorite|toggle-participate)/?$",
        views.toggle,
    ),
]
