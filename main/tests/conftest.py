import pytest
from django.contrib.auth.models import User
from main.models import Task


@pytest.fixture
def user(db):
    return User.objects.create_user(username='testuser', email='test@gmail.com', password='12345')


@pytest.fixture
def rus_task(user):
    return Task.objects.create(
        title="Тестовая задача",
        description="Описание задачи",
        author=user
    )


@pytest.fixture
def en_task(user):
    return Task.objects.create(
        title="Test task",
        description="Test description",
        author=user
    )


@pytest.fixture
def solved_en_task(user):
    return Task.objects.create(
        title="Unsolved test task",
        description="Test description pf unsolved test task",
        completed=True,
        author=user
    )
