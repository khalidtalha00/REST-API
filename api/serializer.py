from rest_framework import serializers
from .models import Blogpost

class BlogpostSerializer(serializers.ModelSerializer):
    class Meta:
        model=Blogpost
        fields=['id','topic','content','published_date']
