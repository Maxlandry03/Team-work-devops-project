from django.urls import path

from . import views

app_name = "community"

urlpatterns = [
    path("help/", views.help_list, name="help_list"),
    path("help/new/", views.help_create, name="help_create"),
    path("help/<int:pk>/", views.help_detail, name="help_detail"),
    path("help/<int:pk>/close/", views.help_close, name="help_close"),
]
