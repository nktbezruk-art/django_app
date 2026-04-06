import pytest
from main.models import Task


@pytest.mark.django_db
def test_task_model():
    task = Task.objects.create(title="Тестовая задача")
    assert task.title == "Тестовая задача"
    assert task.slug == "testovaia-zadacha"
    assert task.completed is False
    assert task.created is not None
