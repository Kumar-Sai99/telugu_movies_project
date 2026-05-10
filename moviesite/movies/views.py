from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from collections import defaultdict
from .models import Movie, Person, MovieMedia, MovieCast


def landing(request):
    return render(request, 'movies/landing.html')


def movie_list(request):
    query = request.GET.get('q', '').strip()

    if query:
        movies = Movie.objects.filter(title__icontains=query) | \
                 Movie.objects.filter(genre__icontains=query) | \
                 Movie.objects.filter(cast__person__name__icontains=query)
        movies = movies.distinct()
    else:
        movies = Movie.objects.all()

    slideshow_movies = Movie.objects.filter(
        media__media_type='poster',
        media__is_primary=True
    ).distinct()

    genre_movies = defaultdict(list)
    for movie in movies:
        genre_movies[movie.genre].append(movie)

    genre_order = ['Action', 'Comedy', 'Drama', 'Romance', 'Thriller', 'Horror', 'Family']
    sorted_genre_movies = {}
    for genre in genre_order:
        if genre in genre_movies:
            sorted_genre_movies[genre] = genre_movies[genre]
    for genre in genre_movies:
        if genre not in sorted_genre_movies:
            sorted_genre_movies[genre] = genre_movies[genre]

    return render(request, 'movies/movie_list.html', {
        'genre_movies':     sorted_genre_movies,
        'slideshow_movies': slideshow_movies,
        'query':            query
    })


def movie_detail(request, pk):
    movie   = get_object_or_404(Movie, pk=pk)
    poster  = movie.media.filter(media_type='poster', is_primary=True).first()
    trailer = movie.media.filter(media_type='trailer').first()
    cast    = movie.cast.filter(role='actor')
    crew    = movie.cast.exclude(role='actor')
    stills  = movie.media.filter(media_type='still')

    return render(request, 'movies/movie_detail.html', {
        'movie':   movie,
        'poster':  poster,
        'trailer': trailer,
        'cast':    cast,
        'crew':    crew,
        'stills' : stills,
    })

def person_detail(request, pk, movie_id):
    person          = get_object_or_404(Person, pk=pk)
    acted_movies    = Movie.objects.filter(cast__person=person, cast__role='actor').distinct()
    directed_movies = Movie.objects.filter(cast__person=person, cast__role='director').distinct()
    written_movies  = Movie.objects.filter(cast__person=person, cast__role='writer').distinct()

    return render(request, 'movies/person_detail.html', {
        'person':          person,
        'movie_id':        movie_id,
        'acted_movies':    acted_movies,
        'directed_movies': directed_movies,
        'written_movies':  written_movies,
    })


def search_movies(request):
    q = request.GET.get('q', '').strip()
    results = []
    if q:
        movies = Movie.objects.filter(title__icontains=q) | \
                 Movie.objects.filter(genre__icontains=q) | \
                 Movie.objects.filter(cast__person__name__icontains=q)
        movies = movies.distinct()[:8]
        for movie in movies:
            poster = movie.media.filter(media_type='poster', is_primary=True).first()
            results.append({
                'id':     movie.id,
                'title':  movie.title,
                'year':   movie.release_year or '',
                'rating': movie.rating or '',
                'poster': poster.image.url if poster and poster.image else '',
            })
    return JsonResponse({'results': results})