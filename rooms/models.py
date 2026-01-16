from django.db import models

# Mood model
class Mood(models.Model):
    id = models.SlugField(primary_key=True)  
    name = models.CharField(max_length=50)
    emoji = models.CharField(max_length=5)
    description = models.TextField()

    # for CSS gradient
    gradient = models.CharField(max_length=255)  
    primary_color = models.CharField(max_length=50, blank=True, null=True)
    secondary_color = models.CharField(max_length=50, blank=True, null=True)
    accent_color = models.CharField(max_length=50, blank=True, null=True)
    text_color = models.CharField(max_length=50, blank=True, null=True)

    def __str__(self):
        return self.name


# Quote model
class Quote(models.Model):
    mood = models.ForeignKey(Mood, related_name="quotes", on_delete=models.CASCADE)
    text = models.TextField()
    author = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return f'"{self.text}" - {self.author}' if self.author else f'"{self.text}"'


# Track model
class Track(models.Model):
    mood = models.ForeignKey(Mood, related_name='tracks', on_delete=models.CASCADE)
    title = models.CharField(max_length=255)
    artist = models.CharField(max_length=255)
    file = models.CharField(max_length=255)  

    def __str__(self):
        return f"{self.title} by {self.artist}"


# Daily journal entries per user session
class JournalEntry(models.Model):
    session_key = models.CharField(max_length=40)
    mood = models.ForeignKey(Mood, on_delete=models.CASCADE)

    track = models.ForeignKey(Track, on_delete=models.SET_NULL, null=True, blank=True)

    quote = models.ForeignKey( 
        Quote,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )
    note = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.mood.name} – {self.created_at}"