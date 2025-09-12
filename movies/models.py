from django.db import models
from django.utils import timezone

class Genre(models.Model):
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name

class Movie(models.Model):
    title = models.CharField(max_length=255)
    genre = models.ForeignKey(Genre, on_delete=models.CASCADE)
    release_year = models.PositiveIntegerField()
    daily_rate = models.DecimalField(max_digits=5, decimal_places=2)
    number_in_stock = models.PositiveIntegerField()
    date_created = models.DateTimeField(default=timezone.now)