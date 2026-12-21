from django.test import TestCase
from django.urls import reverse
from django.contrib.auth import get_user_model
from .models import Project, Skill

User = get_user_model()


class TeamFinderTests(TestCase):
    def setUp(self):
        self.u1 = User.objects.create_user(
            email="u1@test.ru", password="pass", name="A", surname="B"
        )
        self.u2 = User.objects.create_user(
            email="u2@test.ru", password="pass", name="C", surname="D"
        )
        self.skill = Skill.objects.create(name="Python")
        self.p = Project.objects.create(name="Test", description="Desc", owner=self.u1)
        self.p.skills.add(self.skill)

    def test_project_list(self):
        r = self.client.get("/projects/list/")
        self.assertEqual(r.status_code, 200)

    def test_favorite_toggle(self):
        self.client.force_login(self.u2)
        r = self.client.post(f"/projects/{self.p.pk}/favorite/")
        self.assertEqual(r.status_code, 200)
        self.assertTrue(self.p.favorites.filter(id=self.u2.id).exists())

    def test_join(self):
        self.client.force_login(self.u2)
        self.client.post(f"/projects/{self.p.pk}/join/")
        self.assertTrue(self.p.participants.filter(id=self.u2.id).exists())

    def test_filter_skill(self):
        r = self.client.get("/projects/list/?skill=Python")
        self.assertContains(r, "Test")

    def test_account_and_project(self):
        self.client.post(
            "/users/register/",
            dict(
                name="Иван",
                surname="Левин",
                email="demo@example.org",
                password="demo12345",
            ),
        )
        self.assertRedirects(
            self.client.post(
                "/users/login/", dict(email="demo@example.org", password="demo12345")
            ),
            "/projects/list/",
        )
        self.client.post(
            "/projects/create-project/",
            dict(name="Клуб", description="Описание", status="open"),
        )
        p = Project.objects.get(name="Клуб")
        self.assertIn(p.owner, p.participants.all())
        for path in [
            "/users/edit-profile/",
            "/users/change-password/",
            "/projects/favorites/",
            "/users/list/",
            f"/users/{p.owner_id}/",
            f"/projects/{p.pk}/",
            f"/projects/{p.pk}/edit/",
        ]:
            self.assertEqual(self.client.get(path).status_code, 200, path)
        self.client.force_login(self.u2)
        self.assertEqual(
            self.client.post(f"/projects/{p.pk}/complete/").status_code, 403
        )
