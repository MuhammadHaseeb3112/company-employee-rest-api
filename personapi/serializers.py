from rest_framework import serializers
from .models import Person, Job
from django.contrib.auth.models import User

class JobSerializer(serializers.ModelSerializer):
    class Meta:
        model = Job
        fields = '__all__'


class PersonSerializer(serializers.ModelSerializer):
    job = JobSerializer(read_only=True)  # Nested job info
    job_id = serializers.PrimaryKeyRelatedField(
        queryset=Job.objects.all(), source='job', write_only=True, required=False
    )

    class Meta:
        model = Person
        fields = ['id', 'name', 'age', 'email', 'address', 'phone_number', 'job', 'job_id']

class RegisterUserSerializer(serializers.Serializer):
    username = serializers.CharField(max_length=150)
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        if data['username']:
            if User.objects.filter(username=data['username']).exists():
                raise serializers.ValidationError("Username already exists.")
            if data['email']:
                if User.objects.filter(email=data['email']).exists():
                    raise serializers.ValidationError("Email already exists.")
            return data
        
        
    def create(self, validated_data):

        user = User.objects.create_user(
        username=validated_data["username"],
        email=validated_data["email"],
        password=validated_data["password"]
        )

        return user

class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)
