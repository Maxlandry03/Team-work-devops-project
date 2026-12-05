
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import NeedForm, ReplyForm
from .models import Need


def need_list(request):
    needs = Need.objects.select_related("author").order_by("-created_at")

    town = request.GET.get("town", "").strip()
    keyword = request.GET.get("q", "").strip()

    if town:
        needs = needs.filter(town__icontains=town)

    if keyword:
        needs = needs.filter(
            Q(title__icontains=keyword)
            | Q(description__icontains=keyword)
            | Q(town__icontains=keyword)
        )

    towns = (
        Need.objects.order_by("town")
        .values_list("town", flat=True)
        .distinct()
    )

    return render(request, "needs/need_list.html", {
        "needs": needs,
        "towns": towns,
        "selected_town": town,
        "query": keyword,
    })


@login_required(login_url="/login/")
def need_create(request):
    form = NeedForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        need = form.save(commit=False)
        need.author = request.user
        need.save()

        messages.success(request, "Your need has been published.")
        return redirect("needs:need_detail", pk=need.pk)

    return render(request, "needs/need_form.html", {"form": form})


def need_detail(request, pk):
    need = get_object_or_404(
        Need.objects.select_related("author"),
        pk=pk
    )

    replies = need.replies.select_related("author").order_by("created_at")

    return render(request, "needs/need_detail.html", {
        "need": need,
        "replies": replies,
        "reply_form": ReplyForm(),
    })


@login_required(login_url="/login/")
@require_POST
def add_reply(request, pk):
    need = get_object_or_404(Need, pk=pk)
    form = ReplyForm(request.POST)

    if form.is_valid():
        reply = form.save(commit=False)
        reply.need = need
        reply.author = request.user
        reply.save()
        messages.success(request, "Your reply has been added.")
    else:
        messages.error(request, "Please enter a valid reply.")

    return redirect("needs:need_detail", pk=pk)


@login_required(login_url="/login/")
@require_POST
def mark_fulfilled(request, pk):
    need = get_object_or_404(Need, pk=pk)

    if need.author_id != request.user.id:
        messages.error(
            request,
            "Only the author can mark this need as fulfilled."
        )
    else:
        need.is_fulfilled = True
        need.save(update_fields=["is_fulfilled"])
        messages.success(request, "This need has been marked as fulfilled.")

    return redirect("needs:need_detail", pk=pk)
