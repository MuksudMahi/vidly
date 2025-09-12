from django.contrib import admin
from .models import Genre, Movie

class GenreAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    #search_fields = ('name',)

class MovieAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'genre', 'release_year', 'daily_rate', 'number_in_stock', 'date_created')
    exclude = ('date_created', )
    #list_filter = ('genre', 'release_year')
    #search_fields = ('title',)

admin.site.register(Genre, GenreAdmin)
admin.site.register(Movie, MovieAdmin)

# Register your models here.
