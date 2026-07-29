from django.contrib.auth import get_user_model
from django.test import TestCase
from django.utils import timezone

from .models import Post


class PostModelTests(TestCase):
    def test_new_posts_are_published_by_default(self):
        user = get_user_model().objects.create_user(
            username='alice',
            password='testpass'
        )
        post = Post.objects.create(
            title='Test Post',
            slug='test-post',
            author=user,
            body='Hello world',
            publish=timezone.now(),
        )

        self.assertEqual(post.status, Post.Status.PUBLISHED)
        self.assertIn(post, Post.published.all())
