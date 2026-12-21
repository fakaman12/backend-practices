from django.conf import settings
from django.db import models


class Skill(models.Model):
    name = models.CharField("Название", max_length=124, unique=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class Project(models.Model):
    STATUS_OPEN = "open"
    STATUS_CLOSED = "closed"
    STATUS_CHOICES = [(STATUS_OPEN, "Открыт"), (STATUS_CLOSED, "Закрыт")]
    name = models.CharField("Название", max_length=200)
    description = models.TextField("Описание", blank=True, default="")
    github_url = models.URLField("GitHub", blank=True, default="")
    status = models.CharField(max_length=6, choices=STATUS_CHOICES, default=STATUS_OPEN)
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="owned_projects",
    )
    participants = models.ManyToManyField(
        settings.AUTH_USER_MODEL, blank=True, related_name="participated_projects"
    )
    favorites = models.ManyToManyField(
        settings.AUTH_USER_MODEL, blank=True, related_name="favorites"
    )
    skills = models.ManyToManyField(Skill, blank=True, related_name="projects")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.name

    @property
    def interested_users(self):
        return self.favorites
