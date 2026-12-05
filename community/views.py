from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import HelpPostForm
from .models import HelpPost


def help_list(request):
    posts = HelpPost.objects.all().order_by("-created_at")
    kind = request.GET.get("kind", "")
    category = request.GET.get("category", "")
    town = request.GET.get("town", "").strip()
    if kind:
        posts = posts.filter(kind=kind)
    if category:
        posts = posts.filter(category=category)
    if town:
        posts = posts.filter(town__icontains=town)
    context = {
        "posts": posts,
        "kind": kind,
        "category": category,
        "town": town,
        "kind_choices": HelpPost.KIND_CHOICES,
        "category_choices": HelpPost.CATEGORY_CHOICES,
    }
    return render(request, "community/help_list.html", context)


@login_required
def help_create(request):
    if request.method == "POST":
        form = HelpPostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            return redirect("community:help_detail", pk=post.pk)
    else:
        form = HelpPostForm()
    return render(request, "community/help_form.html", {"form": form})


def help_detail(request, pk):
    post = get_object_or_404(HelpPost, pk=pk)
    return render(request, "community/help_detail.html", {"post": post})


@login_required
@require_POST
def help_close(request, pk):
    post = get_object_or_404(HelpPost, pk=pk)
    if post.author != request.user:
        return HttpResponseForbidden("Only the author can close this post.")
    post.is_closed = True
    post.save()
    return redirect("community:help_detail", pk=post.pk)
