import pytest
from django.urls import reverse
from main.models import Task


@pytest.mark.views
def test_login_required(client):
    url = reverse('main:index')
    response = client.get(url)
    assert response.status_code == 302
    assert '/login' in response.url


@pytest.mark.views
def test_index_page(client, user):
    client.force_login(user)
    url = reverse('main:index')
    response = client.get(url)
    assert response.status_code == 200


@pytest.mark.views
def test_toggle_task(client, user, en_task):
    client.force_login(user)
    url = reverse('main:toggle_task', args=[en_task.slug])
    response = client.post(url)
    assert response.status_code == 302

    task = Task.objects.get(pk=en_task.pk)
    assert task.completed != en_task.completed


@pytest.mark.views
def test_about_page(client):
    url = reverse('main:about')
    response = client.get(url)
    assert response.status_code == 200


@pytest.mark.views
def test_contact_page(client):
    url = reverse('main:contact')
    response = client.get(url)
    assert response.status_code == 200


@pytest.mark.views
def test_all_task_page(client, user, rus_task, en_task):
    client.force_login(user)
    url = reverse('main:all_tasks')
    response = client.get(url)
    assert response.status_code == 200
    assert len(response.context['all_tasks']) == 2


@pytest.mark.views
def test_unsolved_task_page(client, user, solved_en_task, en_task):
    client.force_login(user)
    url = reverse('main:unsolved_tasks')
    response = client.get(url)
    assert response.status_code == 200
    assert len(response.context['unsolved_tasks']) == 1
    assert solved_en_task not in response.context['unsolved_tasks']
    assert en_task in response.context['unsolved_tasks']


@pytest.mark.views
def test_solved_task_page(client, user, solved_en_task, en_task):
    client.force_login(user)
    url = reverse('main:solved_tasks')
    response = client.get(url)
    assert response.status_code == 200
    assert len(response.context['solved_tasks']) == 1
    assert en_task not in response.context['solved_tasks']
    assert solved_en_task in response.context['solved_tasks']


@pytest.mark.views
def test_task_detail(client, user, en_task):
    client.force_login(user)
    url = reverse('main:task_detail', args=[en_task.slug])
    response = client.get(url)
    assert response.status_code == 200
    assert response.context['task'] == en_task


@pytest.mark.views
def test_create_task_get(client, user):
    client.force_login(user)
    url = reverse('main:create_task')
    response = client.get(url)
    assert response.status_code == 200
    assert 'form' in response.context


@pytest.mark.views
def test_create_task_post(client, user, en_task):
    client.force_login(user)
    url = reverse('main:create_task')
    data = {
        'title': 'Test',
        'description': 'Description',
        'deadline': '2026-04-10'
    }
    response = client.post(url, data)
    assert response.status_code == 302

    task = Task.objects.get(title=data['title'], description=data['description'])
    assert reverse('main:task_detail', args=[task.slug]) == response.url


@pytest.mark.views
def test_delete_task(client, user, en_task):
    client.force_login(user)
    url = reverse('main:delete_task', args=[en_task.slug])
    response = client.post(url)
    assert response.status_code == 302

    task = Task.objects.filter(pk=en_task.pk).first()
    assert task is None


@pytest.mark.views
def test_edit_task_get(client, user, en_task):
    client.force_login(user)
    url = reverse('main:edit_task', args=[en_task.slug])
    response = client.get(url)
    assert response.status_code == 200
    assert 'form' in response.context


@pytest.mark.views
def test_edit_task_post(client, user, en_task):
    client.force_login(user)
    url = reverse('main:edit_task', args=[en_task.slug])
    data = {
        'title': 'kvdnjrenvjenrj',
        'description': en_task.description,
        'deadline': en_task.deadline.strftime('%Y-%m-%d'),
    }
    response = client.post(url, data)
    assert response.status_code == 302

    task = Task.objects.get(title=data['title'])
    assert task.title != en_task.title
    assert reverse('main:task_detail', args=[task.slug]) == response.url
