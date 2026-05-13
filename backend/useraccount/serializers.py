from rest_framework import serializers

from .models import User


class UserDetailSerializer(serializers.ModelSerializer):

  class Meta:
    model = User
    fields = ['id', 'name', 'email', 'avatar', 'avatar_url']
    read_only_fields = ['id', 'avatar_url']
