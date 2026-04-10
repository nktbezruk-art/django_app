import pytest
from datetime import datetime
from main.models import Task


@pytest.mark.models
def test_task_model(rus_task):
    task = rus_task
    assert task.title == "Тестовая задача"
    assert task.slug == "testovaia-zadacha"
    assert task.completed is False
    assert task.created is not None


@pytest.mark.models
def test_task_model_str(rus_task):
    task = rus_task
    assert str(task) == "Тестовая задача"


@pytest.mark.models
def test_mark_model_slug(en_task):
    task = en_task
    assert task.slug == "test-task"


@pytest.mark.models
def test_unique_slug(user):
    task1 = Task.objects.create(
        title="Test task",
        description="Test description",
        author=user
    )
    task2 = Task.objects.create(
        title="Test task",
        description="Test description",
        author=user
    )

    assert task1.slug != task2.slug


@pytest.mark.models
def test_task_model_completed(en_task):
    task = en_task
    assert task.completed is False
    assert task.completed_at is None
    task.completed = True
    task.save()
    assert isinstance(task.completed_at, datetime)
    task.completed = False
    task.save()
    assert task.completed_at is None
