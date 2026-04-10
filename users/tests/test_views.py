import pytest
from django.urls import reverse
from django.contrib.auth.models import User


@pytest.mark.views
def test_register_page_get(client):
    url = reverse('users:register')
    response = client.get(url)
    assert response.status_code == 200
    assert 'form' in response.context


@pytest.mark.views
@pytest.mark.django_db
def test_register_page_post(client):
    url = reverse('users:register')
    data = {
        'username': 'newuser123',
        'email': 'test@example.com',
        'password1': 'testpassword123',
        'password2': 'testpassword123',
    }
    response = client.post(url, data)
    assert response.status_code == 302
    assert response.url == reverse('main:index')

    user = User.objects.get(username='newuser123')
    assert user.check_password('testpassword123')
