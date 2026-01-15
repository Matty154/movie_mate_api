from rest_framework import serializers
from .models import Film

class FilmSerializer(serializers.ModelSerializer):
    class Meta:
        model = Film
        # Tu mówimy: "Przetłumacz te konkretne pola na JSON"
        fields = ['id', 'tytul', 'opis', 'premiera', 'imdb_rating']