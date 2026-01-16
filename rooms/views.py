from django.http import JsonResponse
from django.shortcuts import render, redirect
from .models import Mood, Track,JournalEntry, Quote
from .moods import shuffle_list
from django.views.decorators.http import require_POST
from django.utils.timezone import now


def index(request):
    
    moods = Mood.objects.all()
    error = request.GET.get("error")
    return render(request, "rooms/index.html", {
        "moods": moods,
        "error": error
        })




def custom_mood(request):
    query = request.GET.get("mood", "").strip().lower()

    if not query:
        return redirect("index")

    
    mood = Mood.objects.filter(name__icontains=query).first()
    if mood:
        return redirect("room", mood_id=mood.id)

    
    track = Track.objects.filter(title__icontains=query).select_related("mood").first()
    if track:
        return redirect(f"/room/{track.mood.id}/?play={track.id}")

    
    return redirect("/?error=No results found")




def room(request, mood_id):
    try:
        mood = Mood.objects.get(id=mood_id)
    except Mood.DoesNotExist:
        return render(request, "rooms/404.html", status=404)

  
    quotes = shuffle_list(list(mood.quotes.all()))
    tracks = shuffle_list(list(mood.tracks.all()))

    context = {
        "mood": mood,
        "quotes": quotes,
        "tracks": tracks,
    }

    return render(request, "rooms/room.html", context)



def journal(request):
    if not request.session.session_key:
        entries = []
    else:
        entries = JournalEntry.objects.filter(
            session_key=request.session.session_key
        ).order_by("-created_at")

    return render(request, "rooms/journal.html", {
        "entries": entries
    })




@require_POST
def save_quote(request):

    if not request.session.session_key:
        request.session.save()
    
    session = request.session.session_key
    quote_text = request.POST.get("quote_text")
    mood_id = request.POST.get("mood_id")
    quote_obj = Quote.objects.filter(text=quote_text).first()

    # Look for the LATEST entry for this mood created today in the current session
    entry = JournalEntry.objects.filter(
        session_key=session,
        mood_id=mood_id,
        created_at__date=now().date()
    ).order_by('-created_at').first()

    # If the latest entry already has a DIFFERENT quote, create a new card
    if entry and entry.quote and entry.quote != quote_obj:
        JournalEntry.objects.create(session_key=session, mood_id=mood_id, quote=quote_obj)
    elif entry:
        # If the user clicks the same quote again, treat it as a 'remove' (toggle)
        if entry.quote == quote_obj:
            entry.quote = None
            entry.save()
            # Delete the whole card if it's now completely empty
            if not entry.track: entry.delete()
        else:
            # Add the quote to the existing card (pairing it with a track if one exists)
            entry.quote = quote_obj
            entry.save()
    else:
        # Create a brand new entry if none exists for today
        JournalEntry.objects.create(session_key=session, mood_id=mood_id, quote=quote_obj)
        
    return JsonResponse({"saved": True})




@require_POST
def save_entry(request):
  
    if not request.session.session_key:
        request.session.save()

    mood_id = request.POST.get("mood_id")
    track_id = request.POST.get("track_id")
    track_obj = Track.objects.filter(id=track_id).first()

    # Look for the LATEST entry for this mood created today
    entry = JournalEntry.objects.filter(
        session_key=request.session.session_key,
        mood_id=mood_id,
        created_at__date=now().date()
    ).order_by('-created_at').first()

    # If the latest entry already has a track, create a NEW card for the new song
    if entry and entry.track:
        JournalEntry.objects.create(
            session_key=request.session.session_key,
            mood_id=mood_id,
            track=track_obj
        )
    elif entry:
        # Add the track to the existing card (pairing it with a quote if one exists)
        entry.track = track_obj
        entry.save()
    else:
        # Create a brand new entry
        JournalEntry.objects.create(
            session_key=request.session.session_key,
            mood_id=mood_id,
            track=track_obj
        )

    return redirect("journal")




def today_journal(request):
    if not request.session.session_key:
        entries = []
    else:
        entries = JournalEntry.objects.filter(
            session_key=request.session.session_key,
            created_at__date=now().date()
        )

    return render(request, "rooms/journal.html", {
        "entries": entries
    })