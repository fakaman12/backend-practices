from users.forms import GithubForm
from .models import Project


class ProjectForm(GithubForm):
    class Meta:
        model = Project
        fields = ["name", "description", "github_url", "status"]
