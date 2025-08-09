from rest_framework import serializers
from .models import Leave


class LeaveSerializer(serializers.ModelSerializer):
    class Meta:
        model = Leave
        fields = "__all__"
        read_only_fields = ["user", "status", "applied_at"]


class LeaveListSerializer(serializers.ModelSerializer):
    user_username = serializers.CharField(source="user.username", read_only=True)
    user_email = serializers.CharField(source="user.email", read_only=True)

    class Meta:
        model = Leave
        fields = [
            "id",
            "user",
            "user_username",
            "user_email",
            "reason",
            "start_date",
            "end_date",
            "status",
            "applied_at",
        ]
        read_only_fields = ["user", "status", "applied_at"]
