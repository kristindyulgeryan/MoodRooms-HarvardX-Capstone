from rooms.models import Mood, Track, Quote
from random import shuffle

# ====== DATA ======
mood_rooms = {
    "chill": {
        "id": "chill",
        "name": "Chill",
        "emoji": "🌊",
        "description": "Relax and unwind with calming vibes",
        "theme": {
            "gradient": "linear-gradient(135deg, hsl(195 100% 95%) 0%, hsl(210 100% 90%) 50%, hsl(230 100% 95%) 100%)",
            "primary": "199 89% 48%",
            "secondary": "210 80% 70%",
            "accent": "195 90% 60%",
            "textColor": "222 47% 20%",
        },
        "tracks": [
            {"title": "Weightless", "artist": "Wohlklang", "file": "audio/chill_weightless.mp3"},
            {"title": "Sunset Lover", "artist": "Newitt", "file": "audio/chill_sunsetLover.mp3"},
            {"title": "Intro", "artist": "The xx", "file": "audio/chill_intro.mp3"},
            {"title": "Bloom", "artist": "Blooming", "file": "audio/chill_bloom.mp3"},
            {"title": "Electric Feel", "artist": "Rey Elcetrico", "file": "audio/chill_reyElcetrico.mp3"},
        ],
        "quotes": [
            {"text": "Almost everything will work again if you unplug it for a few minutes, including you.", "author": "Anne Lamott"},
            {"text": "The time you enjoy wasting is not wasted time.", "author": "Bertrand Russell"},
            {"text": "Slow down and everything you are chasing will come around and catch you.", "author": "John De Paola"},
            {"text": "Nature does not hurry, yet everything is accomplished.", "author": "Lao Tzu"},
            {"text": "Breathe. Let go. And remind yourself that this very moment is the only one you know you have for sure.", "author": "Oprah Winfrey"},
        ],
    },  

    "focus": {
        "id": "focus",
        "name": "Focus",
        "emoji": "🎯",
        "description": "Deep concentration and productivity mode",
        "theme": {
            "gradient": "linear-gradient(135deg, hsl(220 60% 95%) 0%, hsl(240 50% 92%) 50%, hsl(260 60% 95%) 100%)",
            "primary": "240 60% 50%",
            "secondary": "250 50% 60%",
            "accent": "230 70% 55%",
            "textColor": "240 40% 20%",
        },
        "tracks": [
            {"title": "deadmau5", "artist": "Deadmau5", "file": "audio/focus_deadmau5.mp3"},
            {"title": "Ibiza's Flow", "artist": "Awakenas", "file": "audio/focus_awakenas.mp3"},
            {"title": "Resonance", "artist": "Pierecall", "file": "audio/focus_resonance.mp3"},
            {"title": "Midnight City", "artist": "Infraction", "file": "audio/focus_midnight_city.mp3"},
            {"title": "Don't Fall", "artist": "Eric Naimov", "file": "audio/focus_dont_fall.mp3"},
        ],
        "quotes": [
            {"text": "The successful warrior is the average man, with laser-like focus.", "author": "Bruce Lee"},
            {"text": "Concentrate all your thoughts upon the work at hand. The sun's rays do not burn until brought to a focus.", "author": "Alexander Graham Bell"},
            {"text": "Where focus goes, energy flows.", "author": "Tony Robbins"},
            {"text": "It is during our darkest moments that we must focus to see the light.", "author": "Aristotle"},
            {"text": "The key to success is to focus on goals, not obstacles.", "author": "Tony Robbins"},
        ],
    },  

    "hype": {
        "id": "hype",
        "name": "Hype",
        "emoji": "🔥",
        "description": "Get pumped and energized",
        "theme": {
            "gradient": "linear-gradient(135deg, hsl(40 100% 95%) 0%, hsl(25 100% 90%) 50%, hsl(350 100% 95%) 100%)",
            "primary": "25 95% 55%",
            "secondary": "35 100% 60%",
            "accent": "15 90% 55%",
            "textColor": "20 60% 20%",
        },
        "tracks": [
            {"title": "Blinding Lights", "artist": "The Weeknd", "file": "audio/hype_blinding_lights.mp3"},
            {"title": "Levels", "artist": "Avicii", "file": "audio/hype_levels.mp3"},
            {"title": "Don't Start Now", "artist": "Dua Lipa", "file": "audio/hype_don_t_start_now.mp3"},
            {"title": "Titanium", "artist": "David Guetta ft. Sia", "file": "audio/hype_titanium.mp3"},
            {"title": "Uptown Punk", "artist": "Bruno Mars & Travie Mccoy", "file": "audio/hype_billionaire.mp3"},
        ],
        "quotes": [
            {"text": "Energy and persistence conquer all things.", "author": "Benjamin Franklin"},
            {"text": "The only way to do great work is to love what you do.", "author": "Steve Jobs"},
            {"text": "Believe you can and you're halfway there.", "author": "Theodore Roosevelt"},
            {"text": "Champions keep playing until they get it right.", "author": "Billie Jean King"},
            {"text": "Your energy introduces you before you even speak.", "author": "Gelong Thubten"},
        ],
    },  

    "sad": {
        "id": "sad",
        "name": "Sad",
        "emoji": "🌧️",
        "description": "Feel your emotions and find comfort",
        "theme": {
            "gradient": "linear-gradient(135deg, hsl(210 30% 95%) 0%, hsl(220 40% 90%) 50%, hsl(200 35% 92%) 100%)",
            "primary": "210 40% 50%",
            "secondary": "215 35% 55%",
            "accent": "200 45% 50%",
            "textColor": "210 30% 25%",
        },
        "tracks": [
            {"title": "Someone Like You", "artist": "Adele", "file": "audio/sad_someone_like_you.mp3"},
            {"title": "Fix You", "artist": "Coldplay", "file": "audio/sad_fix_you.mp3"},
            {"title": "Skinny Love", "artist": "Bon Iver", "file": "audio/sad_skinny_love.mp3"},
            {"title": "The Night We Met", "artist": "Lord Huron", "file": "audio/sad_night_met.mp3"},
            {"title": "Hurts", "artist": "Johnny Cash", "file": "audio/sad_hurts.mp3"},
        ],
        "quotes": [
            {"text": "The wound is the place where the Light enters you.", "author": "Rumi"},
            {"text": "Even the darkest night will end and the sun will rise.", "author": "Victor Hugo"},
            {"text": "Tears are words that need to be written.", "author": "Paulo Coelho"},
            {"text": "It's okay to not be okay.", "author": "Naomi Osaka & Simone Biles"},
            {"text": "This too shall pass.", "author": "Abraham Lincoln"},
        ],
    },  

    "happy": {
        "id": "happy",
        "name": "Happy",
        "emoji": "☀️",
        "description": "Celebrate joy and good vibes",
        "theme": {
            "gradient": "linear-gradient(135deg, hsl(50 100% 95%) 0%, hsl(40 100% 90%) 50%, hsl(330 100% 95%) 100%)",
            "primary": "45 100% 50%",
            "secondary": "35 95% 55%",
            "accent": "50 100% 55%",
            "textColor": "30 50% 20%",
        },
        "tracks": [
            {"title": "Happy", "artist": "Pharrell Williams", "file": "audio/happy_happy.mp3"},
            {"title": "stumblin' In", "artist": "Cyril", "file": "audio/happy_stumblin.mp3"},
            {"title": "Juice", "artist": "Lizzo", "file": "audio/happy_juice.mp3"},
            {"title": "Can't Stop the Feeling", "artist": "Justin Timberlake", "file": "audio/happy_stop_feeling.mp3"},
            {"title": "Here Comes the Sun", "artist": "The Beatles", "file": "audio/happy_comes_sun.mp3"},
        ],
        "quotes": [
            {"text": "Happiness is not something ready-made. It comes from your own actions.", "author": "Dalai Lama"},
            {"text": "The purpose of our lives is to be happy.", "author": "Dalai Lama"},
            {"text": "Happiness is a warm puppy.", "author": "Charles M. Schulz"},
            {"text": "For every minute you are angry you lose sixty seconds of happiness.", "author": "Ralph Waldo Emerson"},
            {"text": "Today is a good day to have a good day.", "author": "John Maxwell"},
        ],
    }, 
}

# ====== HELPER FUNCTION ======
def shuffle_list(items):
    items_copy = items[:]
    shuffle(items_copy)
    return items_copy

# ====== OPTIONAL: Load to DB ======
def load_data():
    for mood_data in mood_rooms.values():
        mood, _ = Mood.objects.get_or_create(
            id=mood_data["id"],
            defaults={
                "name": mood_data["name"],
                "emoji": mood_data["emoji"],
                "description": mood_data["description"],
                "gradient": mood_data["theme"]["gradient"],
                "primary_color": mood_data["theme"]["primary"],
                "secondary_color": mood_data["theme"]["secondary"],
                "accent_color": mood_data["theme"]["accent"],
                "text_color": mood_data["theme"]["textColor"],
            }
        )
        for track in mood_data["tracks"]:
            Track.objects.get_or_create(
                mood=mood,
                title=track["title"], 
                defaults={
                    "artist": track["artist"],
                    "file": track["file"]
                }
            )
        for quote in mood_data["quotes"]:
            Quote.objects.get_or_create(
                mood=mood,
                text=quote["text"], 
                defaults={
                    "author": quote.get("author", "")
                }
            )
    print("✅ Data loaded successfully!")