from django.contrib.auth import get_user_model
from django.test import TestCase
from rest_framework.test import APIClient

from posts.models import Comment, Group, Post

User = get_user_model()


class ApiTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='anton', password='1234')
        self.other = User.objects.create_user(username='ivan', password='1234')
        self.group = Group.objects.create(title='Математика', slug='math', description='desc')
        self.post = Post.objects.create(text='test', author=self.user, group=self.group)
        self.client = APIClient()
        self.client.force_authenticate(user=self.user)

    def test_posts_list_auth(self):
        r = self.client.get('/api/v1/posts/')
        self.assertEqual(r.status_code, 200)

    def test_posts_list_unauth(self):
        r = APIClient().get('/api/v1/posts/')
        self.assertEqual(r.status_code, 401)

    def test_forbidden_other_user(self):
        c = APIClient()
        c.force_authenticate(user=self.other)
        r = c.patch(f'/api/v1/posts/{self.post.id}/', {'text': 'hack'}, format='json')
        self.assertEqual(r.status_code, 403)

    def test_comment_404(self):
        r = self.client.post('/api/v1/posts/99999/comments/', {'text': 'x'}, format='json')
        self.assertEqual(r.status_code, 404)