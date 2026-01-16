from django.contrib import admin
from .models import Mood, Quote, Track, JournalEntry

admin.site.register(Mood)
admin.site.register(Quote)
admin.site.register(Track)
admin.site.register(JournalEntry)
