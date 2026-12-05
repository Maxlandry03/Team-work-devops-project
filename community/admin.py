from django.contrib import admin

from .models import Announcement, HelpPost

admin.site.register(HelpPost)
admin.site.register(Announcement)
