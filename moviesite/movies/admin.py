from django.contrib import admin
from .models import Movie, Person, MovieMedia, MovieCast


# ── INLINES ──────────────────────────────────────────

class MovieMediaInline(admin.TabularInline):
    model  = MovieMedia
    extra  = 1
    fields = ('media_type', 'image', 'video_file', 'video_url', 'is_primary')


class MovieCastInline(admin.TabularInline):
    model  = MovieCast
    extra  = 1
    fields = ('person', 'role', 'character')


# ── MOVIE ────────────────────────────────────────────

@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display  = ('title', 'release_year', 'rating', 'genre', 'language')
    list_filter   = ('genre', 'release_year', 'language')
    search_fields = ('title',)
    ordering      = ('-release_year',)
    inlines       = [MovieCastInline, MovieMediaInline]

    fieldsets = (
        ('Basic Info', {
            'fields': ('title', 'release_year', 'genre', 'language', 'country')
        }),
        ('Ratings & Finance', {
            'fields': ('rating', 'budget', 'box_office')
        }),
        ('Credits', {
            'fields': ('producer', 'awards')
        }),
        ('Description', {
            'fields': ('description',)
        }),
    )


# ── PERSON ───────────────────────────────────────────

@admin.register(Person)
class PersonAdmin(admin.ModelAdmin):
    list_display  = ('name', 'role', 'born')
    search_fields = ('name',)
    list_filter   = ('role',)
    ordering      = ('name',)


# ── MOVIE MEDIA ──────────────────────────────────────

@admin.register(MovieMedia)
class MovieMediaAdmin(admin.ModelAdmin):
    list_display = ('movie', 'media_type', 'is_primary')
    list_filter  = ('media_type',)


# ── MOVIE CAST ───────────────────────────────────────

@admin.register(MovieCast)
class MovieCastAdmin(admin.ModelAdmin):
    list_display  = ('movie', 'person', 'role', 'character')
    list_filter   = ('role',)
    search_fields = ('movie__title', 'person__name')