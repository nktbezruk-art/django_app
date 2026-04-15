from rest_framework import serializers
from django.contrib.auth.models import User
from main.models import Task


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['username', 'email']


class TaskSerializer(serializers.ModelSerializer):
    author = UserSerializer(read_only=True)

    class Meta:
        model = Task
        fields = ['title', 'description', 'author', 'deadline', 'completed', 'created', 'completed_at']
        read_only_fields = ['author', 'created', 'completed_at']
