
from django.contrib import admin
from .models import Provider, Review


@admin.register(Provider)
class ProviderAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'town', 'phone', 'user')
    list_filter = ('category', 'town')
    search_fields = ('name', 'town', 'phone')


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('provider', 'author', 'rating')
    list_filter = ('rating',)
    search_fields = ('provider__name', 'author__username')
