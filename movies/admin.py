from django.contrib import admin
from .models import Category, Movie, Review


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    prepopulated_fields = {"slug": ("name",)}  # auto-slug from name
    list_display = ("name", "slug")
    search_fields = ("name",)


class ReviewInline(admin.TabularInline):
    """Show reviews inline on the Movie admin page"""
    model = Review
    extra = 1
    readonly_fields = ("user", "created_at")


@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "owner", "release_date", "average_rating", "display_poster")
    list_filter = ("category", "release_date")
    search_fields = ("title", "actors", "description")
    readonly_fields = ("created_at", "average_rating")
    inlines = [ReviewInline]

    def display_poster(self, obj):
        """Show a small poster thumbnail in admin"""
        if obj.poster:
            return f'<img src="{obj.poster.url}" style="height:60px; border-radius:5px;" />'
        return "—"
    display_poster.allow_tags = True
    display_poster.short_description = "Poster"


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ("movie", "user", "stars", "created_at")
    list_filter = ("stars", "created_at")
    search_fields = ("movie__title", "user__username", "comment")
    readonly_fields = ("created_at",)
