# serializers.py
from rest_framework import serializers

class IntentSerializer(serializers.Serializer):
    intent = serializers.CharField()
    data = serializers.JSONField()
