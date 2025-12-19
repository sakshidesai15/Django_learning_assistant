from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Subject, Topic, Resource, UserProgress

class UserRegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    password_confirm = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password', 'password_confirm', 'first_name', 'last_name']

    def validate(self, data):
        if data['password'] != data['password_confirm']:
            raise serializers.ValidationError("Passwords don't match")
        return data

    def create(self, validated_data):
        validated_data.pop('password_confirm')
        user = User.objects.create_user(**validated_data)
        return user

class SubjectSerializer(serializers.ModelSerializer):
    topics_count = serializers.IntegerField(read_only=True)
    
    class Meta:
        model = Subject
        fields = ['id', 'name', 'description', 'topics_count', 'created_at']

class TopicSerializer(serializers.ModelSerializer):
    subject_name = serializers.CharField(source='subject.name', read_only=True)
    
    class Meta:
        model = Topic
        fields = ['id', 'name', 'subject', 'subject_name', 'difficulty_level', 'created_at']

class ResourceSerializer(serializers.ModelSerializer):
    topic_name = serializers.CharField(source='topic.name', read_only=True)
    
    class Meta:
        model = Resource
        fields = ['id', 'title', 'topic', 'topic_name', 'resource_type', 'url', 'content', 'difficulty_level', 'estimated_time_minutes']

class UserProgressSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProgress
        fields = ['id', 'resource', 'status', 'progress_percentage', 'time_spent_minutes', 'created_at', 'updated_at']
        read_only_fields = ['user']