import pytest
from users.forms import RegisterUserForm


@pytest.mark.forms
@pytest.mark.django_db
def test_valid_form():
    form = RegisterUserForm({
        'username': 'testuser',
        'email': 'test@example.com',
        'password1': 'testpassword',
        'password2': 'testpassword'
    })
    assert form.is_valid()


@pytest.mark.forms
@pytest.mark.django_db
@pytest.mark.parametrize('username, email, password1, password2, expected_error', [
    ('', 'test@example.com', 'pass123', 'pass123', 'username'),
    ('testuser', '', 'pass123', 'pass123', 'email'),
    ('testuser', 'test@example.com', '123', '123', 'password2'),
    ('testuser', 'test@example.com', 'pass123', 'pass456', 'password2'),
])
def test_invalid_form(username, email, password1, password2, expected_error):
    form = RegisterUserForm(data={
        'username': username,
        'email': email,
        'password1': password1,
        'password2': password2,
    })
    assert not form.is_valid()
    assert expected_error in form.errors
