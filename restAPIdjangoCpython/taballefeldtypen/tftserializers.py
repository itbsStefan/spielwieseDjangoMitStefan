from rest_framework import serializers
from .models import Taballefeldtypen



class TftSerializer(serializers.ModelSerializer):
    class Meta:
        model=Taballefeldtypen
        fields=['id', 'text16']