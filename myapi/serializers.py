from rest_framework import serializers

class CourseSerializer(serializers.Serializer):
    id = serializers.CharField()
    org = serializers.CharField()
    number = serializers.CharField()
    title = serializers.CharField()
    start = serializers.DateTimeField(allow_null=True)
