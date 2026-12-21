from django.contrib.auth.models import (
    AbstractBaseUser,
    BaseUserManager,
    PermissionsMixin,
)
from django.db import models
from django.utils import timezone


class UserManager(BaseUserManager):
    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError("Email обязателен")
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        return self.create_user(email, password, **extra_fields)


class User(AbstractBaseUser, PermissionsMixin):
    email = models.EmailField("Email", unique=True)
    name = models.CharField("Имя", max_length=124)
    surname = models.CharField("Фамилия", max_length=124)
    avatar = models.ImageField("Аватар", upload_to="avatars/", blank=True, default="")
    about = models.TextField("О себе", max_length=256, blank=True, default="")
    phone = models.CharField(
        "Телефон", max_length=12, blank=True, null=True, unique=True
    )
    github_url = models.URLField("GitHub", blank=True, default="")
    skills = models.ManyToManyField("projects.Skill", blank=True, related_name="users")
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    date_joined = models.DateTimeField(default=timezone.now)

    objects = UserManager()
    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["name", "surname"]

    class Meta:
        ordering = ["-date_joined"]

    def __str__(self):
        return f"{self.name} {self.surname}".strip() or self.email

    def save(self, *args, **kwargs):
        if not self.avatar and self.name:
            from io import BytesIO
            from PIL import Image, ImageDraw, ImageFont
            from django.core.files.base import ContentFile

            canvas = Image.new("RGB", (192, 192), "#d4e6f4")
            for fontname in (
                "Arial.ttf",
                "DejaVuSans.ttf",
                "/System/Library/Fonts/Supplemental/Arial.ttf",
            ):
                try:
                    font = ImageFont.truetype(fontname, 96)
                    break
                except OSError:
                    continue
            else:
                font = ImageFont.load_default(size=96)
            ImageDraw.Draw(canvas).text(
                (96, 92), self.name[0].upper(), anchor="mm", font=font, fill="#264469"
            )
            buf = BytesIO()
            canvas.save(buf, "PNG")
            self.avatar.save("initial.png", ContentFile(buf.getvalue()), save=False)
        super().save(*args, **kwargs)
