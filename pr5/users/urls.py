from django.urls import path
from django.contrib.auth.decorators import login_required
from .views import account, people, profile

urlpatterns = [path("list/", people), path("<int:pk>/", profile)]
for action in ["login", "register", "logout", "edit_profile", "change_password"]:
    view = account if action in ("login", "register") else login_required(account)
    urlpatterns.append(path(action.replace("_", "-") + "/", view, {"action": action}))
