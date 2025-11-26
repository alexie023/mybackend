from django.contrib.auth.hashers import make_password
from rest_framework import serializers

from .models import UserRegistration


class RegistrationSerializer(serializers.ModelSerializer):
    # Make password optional on updates (PUT/PATCH) but enforce on create
    password = serializers.CharField(write_only=True, required=False, allow_blank=True)

    class Meta:
        model = UserRegistration
        fields = [
            "id",
            "first_name",
            "last_name",
            "email",
            "password",
            "gender",
            "profile_picture",
            "date_registered",
        ]
        read_only_fields = ["date_registered"]

    def create(self, validated_data):
        # Ensure password is provided when creating a user
        password = validated_data.get("password")
        if not password:
            raise serializers.ValidationError({"password": "This field is required."})
        validated_data["password"] = make_password(password)
        return super().create(validated_data)

    def validate(self, data):
        # If this is a creation (no instance), require password
        if not getattr(self, "instance", None):
            if not data.get("password"):
                raise serializers.ValidationError(
                    {"password": "This field is required."}
                )
        return data

    def update(self, instance, validated_data):
        # If password is provided, hash it; otherwise keep existing
        password = validated_data.get("password", None)
        if password:
            validated_data["password"] = make_password(password)
        return super().update(instance, validated_data)
