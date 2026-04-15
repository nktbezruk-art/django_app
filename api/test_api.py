from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from django.utils import timezone
from main.models import Task


class TaskApiTest(APITestCase):
    def setUp(self):
        # 1. ПОДГОТОВКА
        # Здесь мы создаем всё, что нужно для теста (юзеров, задачи)
        # Этот метод запускается заново перед каждым тестом внутри класса
        self.user = User.objects.create_user(username='Test_user', password='12345')
        self.url = '/api/tasks/'

    def test_create_task(self):
        self.client.login(username='Test_user', password='12345')
        data = {'title': 'Test title',
                'description': 'Test description',
                'deadline': timezone.now().date() + timezone.timedelta(days=1),
                }
        response = self.client.post(self.url, data)
        self.assertEqual(response.status_code, 201)
        self.assertEqual(Task.objects.count(), 1)

    def test_unauthorized_user(self):
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 403)
