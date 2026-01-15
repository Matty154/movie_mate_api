from django.db import models

class Film(models.Model):
    tytul = models.CharField(max_length=100)
    opis = models.TextField(blank=True)
    premiera = models.DateField(null=True, blank=True)
    imdb_rating = models.DecimalField(max_digits=4, decimal_places=2, null=True, blank=True)

    def __str__(self):
        return self.tytul