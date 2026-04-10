from unidecode import unidecode
from django.db import models
from django.utils import timezone
from django.utils.text import slugify
from django.conf import settings


# Create your models here.
class Task(models.Model):
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    slug = models.SlugField(max_length=100, unique=True, blank=True)
    description = models.TextField(null=True, blank=True)
    completed = models.BooleanField(default=False)
    created = models.DateTimeField(auto_now_add=True)
    deadline = models.DateField(default=timezone.now)
    completed_at = models.DateTimeField(null=True, blank=True)

    def save(self, *args, **kwargs):
        # Генерация уникального slug
        if not self.slug:
            base_slug = slugify(unidecode(self.title))
            self.slug = base_slug
            counter = 1
            while Task.objects.filter(slug=self.slug).exists():
                self.slug = f"{base_slug}-{counter}"
                counter += 1

        # Логика completed_at
        if self.pk:
            old_task = Task.objects.filter(pk=self.pk).first()
            if old_task and not old_task.completed and self.completed:
                self.completed_at = timezone.now()
            elif old_task and old_task.completed and not self.completed:
                self.completed_at = None

        super().save(*args, **kwargs)

    class Meta:
        ordering = ['-created']
        verbose_name = 'Задача'
        verbose_name_plural = 'Задачи'

    def __str__(self):
        return self.title
