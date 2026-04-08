from django.forms import ModelForm
from django.forms.widgets import DateInput
from .models import Task


class TaskForm(ModelForm):
    class Meta:
        model = Task
        fields = ['title', 'description', 'deadline']
        widgets = {
            'deadline': DateInput(attrs={'type': 'date'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Проверяем, есть ли уже дата в поле deadline
        if self.instance and self.instance.deadline:
            # Переводим дату из Python-объекта в строку YYYY-MM-DD
            self.initial['deadline'] = self.instance.deadline.strftime('%Y-%m-%d')
