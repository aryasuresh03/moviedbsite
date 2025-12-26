
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q, Avg
from django.db.models import Avg
from .models import Movie, Category

from .models import Movie, Category, Review
from .forms import MovieForm, CategoryForm

# ✅ 1. Movie list (with optional category filter)
def movie_list(request):
    qs = Movie.objects.select_related('category').annotate(
        average_rating=Avg('reviews__stars')
    ).order_by('-created_at')

    category = request.GET.get('category')
    if category:
        qs = qs.filter(category__slug=category)

    q = request.GET.get('q', '').strip()
    if q:
        qs = qs.filter(title__icontains=q)

    categories = Category.objects.all()
    return render(request, 'movies/movie_list.html', {
        'movies': qs,
        'categories': categories,
    })

# ✅ 2. Movie detail (with reviews & review form)
@login_required(login_url='accounts:login')
def movie_detail(request, pk):
    movie = get_object_or_404(Movie, pk=pk)
    reviews = movie.reviews.select_related('user').order_by('-created_at')

    # Check if user already reviewed
    existing_review = None
    if request.user.is_authenticated:
        existing_review = movie.reviews.filter(user=request.user).first()

    if request.method == "POST":
        stars = int(request.POST.get("stars", 0))
        comment = request.POST.get("comment", "").strip()

        if stars < 1 or stars > 5:
            messages.error(request, "Please select a rating between 1 and 5 stars.")
        else:
            if existing_review:
                existing_review.stars = stars
                existing_review.comment = comment
                existing_review.save()
                messages.success(request, "Your review has been updated.")
            else:
                Review.objects.create(movie=movie, user=request.user, stars=stars, comment=comment)
                messages.success(request, "Your review has been added.")
        return redirect('movies:movie_detail', pk=pk)

    avg_rating = movie.average_rating or "No ratings yet"
    return render(
        request,
        'movies/movie_detail.html',
        {'movie': movie, 'reviews': reviews, 'existing_review': existing_review, 'avg_rating': avg_rating},
    )


# ✅ 3. Create new movie
@login_required
def movie_create(request):
    if request.method == 'POST':
        form = MovieForm(request.POST, request.FILES)
        if form.is_valid():
            movie = form.save(commit=False)
            movie.owner = request.user
            movie.save()
            messages.success(request, 'Movie added successfully.')
            return redirect('movies:movie_detail', pk=movie.pk)
    else:
        form = MovieForm()
    return render(request, 'movies/movie_form.html', {'form': form, 'create': True})


# ✅ 4. Edit movie
@login_required
def movie_edit(request, pk):
    movie = get_object_or_404(Movie, pk=pk)
    if movie.owner != request.user and not request.user.is_staff:
        messages.error(request, 'You are not allowed to edit this movie.')
        return redirect('movies:movie_detail', pk=pk)
    if request.method == 'POST':
        form = MovieForm(request.POST, request.FILES, instance=movie)
        if form.is_valid():
            form.save()
            messages.success(request, 'Movie updated successfully.')
            return redirect('movies:movie_detail', pk=pk)
    else:
        form = MovieForm(instance=movie)
    return render(request, 'movies/movie_form.html', {'form': form, 'create': False})


# ✅ 5. Delete movie
@login_required
def movie_delete(request, pk):
    movie = get_object_or_404(Movie, pk=pk)
    if movie.owner != request.user and not request.user.is_staff:
        messages.error(request, 'You are not allowed to delete this movie.')
        return redirect('movies:movie_detail', pk=pk)
    if request.method == 'POST':
        movie.delete()
        messages.success(request, 'Movie deleted successfully.')
        return redirect('movies:movie_list')
    return render(request, 'movies/movie_confirm_delete.html', {'movie': movie})


# ✅ 6. Add new category
@login_required
def category_add(request):
    if not request.user.is_staff:
        messages.error(request, 'Only admin can add categories.')
        return redirect('movies:movie_list')
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Category added successfully.')
            return redirect('movies:movie_list')
    else:
        form = CategoryForm()
    return render(request, 'movies/category_form.html', {'form': form})


# ✅ 7. Search functionality
def search(request):
    q = request.GET.get('q', '').strip()
    qs = Movie.objects.none()
    if q:
        qs = Movie.objects.annotate(average_rating=Avg('reviews__stars')).filter(
            Q(title__icontains=q) |
            Q(description__icontains=q) |
            Q(actors__icontains=q)
        )
    return render(request, 'movies/search_results.html', {'query': q, 'results': qs})