from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .models import Task, Note


class ModelTests(TestCase):
	def setUp(self):
		self.user = User.objects.create_user(username="u1", password="p1")

	def test_task_is_recent(self):
		task = Task.objects.create(user=self.user, title="t1")
		self.assertTrue(task.is_recent())

	def test_note_str_truncates(self):
		short = Note.objects.create(user=self.user, content="a" * 10)
		self.assertEqual(str(short), "a" * 10)
		long = Note.objects.create(user=self.user, content="b" * 60)
		self.assertEqual(str(long), ("b" * 47) + "...")


class TaskCompleteViewTests(TestCase):
	def setUp(self):
		self.user = User.objects.create_user(username="u1", password="p1")
		self.task = Task.objects.create(user=self.user, title="t1", completed=False)

	def test_get_is_rejected(self):
		self.client.login(username="u1", password="p1")
		url = reverse("task_complete", args=[self.task.pk])
		resp = self.client.get(url)
		self.assertEqual(resp.status_code, 302)
		self.task.refresh_from_db()
		self.assertFalse(self.task.completed)

	def test_post_toggles_completion(self):
		self.client.login(username="u1", password="p1")
		url = reverse("task_complete", args=[self.task.pk])
		resp = self.client.post(url)
		self.assertEqual(resp.status_code, 302)
		self.task.refresh_from_db()
		self.assertTrue(self.task.completed)
