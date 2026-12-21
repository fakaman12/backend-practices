import os

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "teamfinder.settings")
import django

django.setup()
from django.contrib.auth import get_user_model
from projects.models import Project, Skill

User = get_user_model()
skills_names = [
    "Python",
    "Django",
    "React",
    "JavaScript",
    "HTML",
    "CSS",
    "PostgreSQL",
    "UI/UX",
]
skills = {n: Skill.objects.get_or_create(name=n)[0] for n in skills_names}

users_data = [
    (
        "maria@yandex.ru",
        "Мария",
        "Петрова",
        "Frontend-разработчик",
        "React, JS, HTML, CSS",
        ["React", "JavaScript", "HTML", "CSS", "UI/UX"],
    ),
    (
        "alex@example.com",
        "Алексей",
        "Иванов",
        "Frontend разработчик с опытом работы в React и TypeScript",
        "React, TypeScript, JavaScript, HTML, CSS",
        ["React", "JavaScript", "HTML", "CSS"],
    ),
    (
        "olga@example.com",
        "Ольга",
        "Васильева",
        "UX/UI дизайнер",
        "Figma, UI/UX, HTML",
        ["UI/UX", "HTML", "CSS"],
    ),
    (
        "ivan@example.com",
        "Иван",
        "Сидоров",
        "Backend разработчик",
        "Python, Django, PostgreSQL",
        ["Python", "Django", "PostgreSQL"],
    ),
]

for email, fn, ln, about, gh, sk in users_data:
    u, created = User.objects.get_or_create(
        email=email,
        defaults={
            "name": fn,
            "surname": ln,
            "about": about,
            "github_url": "",
        },
    )
    if created:
        u.set_password("password")
        u.save()
    for s in sk:
        u.skills.add(skills[s])

projects_data = [
    (
        "Социальная сеть для программистов",
        "Создадим платформу для общения разработчиков, обмена опытом и поиска команды для проектов.",
        "maria@yandex.ru",
        ["Python", "Django", "React"],
        "open",
    ),
    (
        "Приложение для здоровья",
        "Создадим платформу для мониторинга здоровья. Нужны frontend и backend разработчики.",
        "alex@example.com",
        ["React", "JavaScript"],
        "open",
    ),
    (
        "Мобильное приложение для фитнеса",
        "Разрабатываем приложение для отслеживания тренировок и питания.",
        "olga@example.com",
        ["UI/UX", "HTML", "CSS"],
        "open",
    ),
    (
        "Приложение для инвестиций",
        "Ищем UX/UI-дизайнера для разработки приложения.",
        "ivan@example.com",
        ["Python", "Django"],
        "open",
    ),
]

for name, desc, owner_email, sk, status in projects_data:
    owner = User.objects.get(email=owner_email)
    p, created = Project.objects.get_or_create(
        name=name,
        defaults={
            "description": desc,
            "owner": owner,
            "status": status,
            "github_url": "https://github.com/example/project",
        },
    )
    p.participants.add(owner)
    for s in sk:
        p.skills.add(skills[s])

maria = User.objects.get(email="maria@yandex.ru")
alex = User.objects.get(email="alex@example.com")
Project.objects.filter(
    name="Социальная сеть для программистов"
).first().participants.add(alex)
maria.favorites.add(Project.objects.first())
print("Тестовые данные созданы. Логин: maria@yandex.ru / password")
