from rest_framework import serializers
from .models import *
# class studentSerializers(serializers.Serializer):
#     roll=serializers.IntegerField()
#     name=serializers.CharField()
#     place=serializers.CharField()

class studentModelSerializer(serializers.ModelSerializer):
    class Meta:
        model=Students
        fields="__all__"
        