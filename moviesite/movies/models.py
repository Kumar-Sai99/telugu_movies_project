from django.db import models


# ── PERSON ──────────────────────────────────────────
class Person(models.Model):
    ROLE_CHOICES = [
        ('actor',           'Actor'),
        ('director',        'Director'),
        ('writer',          'Writer'),
        ('producer',        'Producer'),
        ('composer',        'Music Composer'),
        ('cinematographer', 'Cinematographer'),
    ]
    name              = models.CharField(max_length=200)
    role              = models.CharField(max_length=100, choices=ROLE_CHOICES, blank=True)
    photo             = models.ImageField(upload_to='persons/', blank=True, null=True)
    alternative_names = models.CharField(max_length=200, blank=True)
    height            = models.CharField(max_length=50, blank=True)
    born              = models.CharField(max_length=100, blank=True)
    parent            = models.CharField(max_length=200, blank=True)
    awards            = models.TextField(blank=True)
    mini_bio          = models.TextField(blank=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['name']


# ── MOVIE ────────────────────────────────────────────
class Movie(models.Model):
    title        = models.CharField(max_length=200)
    release_year = models.IntegerField(blank=True, null=True)
    rating       = models.FloatField(blank=True, null=True)

    #  Changed to CharField so you can store "₹200 Crore" or "200,000,000"
    budget     = models.CharField(max_length=100, blank=True, null=True)
    box_office = models.CharField(max_length=100, blank=True, null=True)

    genre        = models.CharField(max_length=100, blank=True)
    language     = models.CharField(max_length=100, blank=True)
    country      = models.CharField(max_length=100, blank=True)
    producer     = models.CharField(max_length=200, blank=True)
    awards       = models.TextField(blank=True)
    description  = models.TextField(blank=True)

    def __str__(self):
        return f"{self.title} ({self.release_year})"

    class Meta:
        ordering = ['-release_year']

    def get_poster(self):
        media = self.media.filter(media_type='poster', is_primary=True).first()
        return media.image.url if media and media.image else None

    def get_trailer(self):
        media = self.media.filter(media_type='trailer').first()
        return media.video_url if media else None


# ── MOVIE MEDIA ──────────────────────────────────────
class MovieMedia(models.Model):
    MEDIA_TYPES = [
        ('poster',  'Poster'),
        ('trailer', 'Trailer'),
        ('still',   'Still / Screenshot'),
    ]
    movie      = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name='media')
    media_type = models.CharField(max_length=20, choices=MEDIA_TYPES)
    image      = models.ImageField(upload_to='movies/images/', blank=True, null=True)
    video_file = models.FileField(upload_to='movies/trailers/', blank=True, null=True)
    video_url  = models.URLField(blank=True, null=True, help_text="YouTube embed link (optional)")
    is_primary = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.movie.title} — {self.media_type}"

    class Meta:
        verbose_name_plural = 'Movie Media'


# ── MOVIE CAST & CREW ────────────────────────────────
class MovieCast(models.Model):
    ROLE_CHOICES = [
        ('actor',           'Actor'),
        ('director',        'Director'),
        ('writer',          'Writer'),
        ('producer',        'Producer'),
        ('composer',        'Music Composer'),
        ('cinematographer', 'Cinematographer'),
    ]
    movie     = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name='cast')
    person    = models.ForeignKey(Person, on_delete=models.CASCADE, related_name='movie_roles')
    role      = models.CharField(max_length=50, choices=ROLE_CHOICES)
    character = models.CharField(max_length=200, blank=True)


    def __str__(self):
        return f"{self.person.name} — {self.role} in {self.movie.title}"

    class Meta:
        unique_together = ['movie', 'person', 'role']