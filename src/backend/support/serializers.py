from rest_framework import serializers


class ChatMessageSerializer(serializers.Serializer):
    role = serializers.ChoiceField(
        choices=["user", "assistant"]
    )
    content = serializers.CharField(max_length=2000)


class ChatRequestSerializer(serializers.Serializer):
    message = serializers.CharField(
        min_length=1,
        max_length=2000,
        trim_whitespace=True
    )

    language = serializers.ChoiceField(
        choices=["en", "ru"],
        default="en"
    )

    car_id = serializers.IntegerField(
        required=False,
        allow_null=True,
        min_value=1
    )

    history = ChatMessageSerializer(
        many=True,
        required=False,
        max_length=12
    )
