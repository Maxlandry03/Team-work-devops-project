from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Avg
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import ProviderForm, ReviewForm
from .models import Provider, Review


def provider_list(request):
    providers = Provider.objects.select_related('user').annotate(
        average_rating=Avg('reviews__rating')
    ).order_by('name')

    category = request.GET.get('category', '').strip()
    town = request.GET.get('town', '').strip()

    if category:
        providers = providers.filter(category=category)

    if town:
        providers = providers.filter(town__icontains=town)

    return render(request, 'services/provider_list.html', {
        'providers': providers,
        'categories': Provider.CATEGORY_CHOICES,
        'selected_category': category,
        'selected_town': town,
    })


@login_required(login_url='/login/')
def provider_create(request):
    form = ProviderForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        provider = form.save(commit=False)
        provider.user = request.user
        provider.save()

        messages.success(request, 'Your service provider profile was created successfully.')
        return redirect('services:provider_detail', pk=provider.pk)

    return render(request, 'services/provider_form.html', {'form': form})


def provider_detail(request, pk):
    provider = get_object_or_404(
        Provider.objects.select_related('user').annotate(
            average_rating=Avg('reviews__rating')
        ),
        pk=pk
    )

    reviews = provider.reviews.select_related('author').order_by('-pk')

    has_reviewed = False
    if request.user.is_authenticated:
        has_reviewed = Review.objects.filter(
            provider=provider,
            author=request.user
        ).exists()

    return render(request, 'services/provider_detail.html', {
        'provider': provider,
        'reviews': reviews,
        'review_form': ReviewForm(),
        'has_reviewed': has_reviewed,
    })


@login_required(login_url='/login/')
@require_POST
def add_review(request, pk):
    provider = get_object_or_404(Provider, pk=pk)

    if Review.objects.filter(provider=provider, author=request.user).exists():
        messages.error(request, 'You have already reviewed this provider.')
        return redirect('services:provider_detail', pk=provider.pk)

    form = ReviewForm(request.POST)

    if form.is_valid():
        review = form.save(commit=False)
        review.provider = provider
        review.author = request.user
        review.save()
        messages.success(request, 'Your review was submitted successfully.')
    else:
        messages.error(request, 'Please correct the review form and try again.')

    return redirect('services:provider_detail', pk=provider.pk)
