
from django.urls import path
from . import views

app_name = "needs"

urlpatterns = [
    path("", views.need_list, name="need_list"),
    path("new/", views.need_create, name="need_create"),
    path("<int:pk>/", views.need_detail, name="need_detail"),
    path("<int:pk>/reply/", views.add_reply, name="add_reply"),
    path("<int:pk>/fulfill/", views.mark_fulfilled, name="mark_fulfilled"),
]
