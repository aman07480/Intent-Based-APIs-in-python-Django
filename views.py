# views.py
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import IntentSerializer
from .intent_registry import INTENT_MAP
from .models import IntentLog

class IntentAPI(APIView):
    def post(self, request):
        serializer = IntentSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        intent = serializer.validated_data["intent"]
        data = serializer.validated_data["data"]

        if intent not in INTENT_MAP:
            return Response(
                {"error": "Unknown intent"},
                status=status.HTTP_400_BAD_REQUEST
            )

        # Execute intent
        result = INTENT_MAP[intent](data)

        # Log intent
        IntentLog.objects.create(intent=intent, payload=data)

        return Response(result)
