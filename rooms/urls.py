from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('custom/', views.custom_mood, name='custom_mood'),
    path('room/<str:mood_id>/', views.room, name='room'),
    path("journal/", views.journal, name="journal"),
    path("save/", views.save_entry, name="save_entry"),
    path("save-quote/", views.save_quote, name="save_quote"),
]
