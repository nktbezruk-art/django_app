import pytest
from main.forms import TaskForm


@pytest.mark.forms
def test_form_valid_data():
    form_data = {
        'title': 'Test task',
        'deadline': '2026-04-09'
    }
    form = TaskForm(data=form_data)
    assert form.is_valid()


@pytest.mark.forms
def test_form_invalid_data():
    form_data = {
        'deadline': '2026-04-09'
    }
    form = TaskForm(data=form_data)
    assert not form.is_valid()
    assert 'title' in form.errors
