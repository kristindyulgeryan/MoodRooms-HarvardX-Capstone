# MoodRooms: A Daily Multimedia Sanctuary

## 🌐 Live Demo

You can explore the live application here:  
🚀 **[MoodRooms - Multimedia Wellness Sanctuary](https://mood-room.onrender.com/)**

> **Note:** The project is hosted on a free instance on **Render**. If the link takes a few seconds to load, the server is simply "waking up" from sleep mode.

## Distinctiveness and Complexity

### Distinctiveness

**MoodRooms** is a multimedia wellness and focus application designed to provide users with an immersive digital environment tailored to their emotional state. Unlike the standard CS50W projects, such as the **Commerce** (e-commerce) or **Network** (social media), MoodRooms does not focus on transactions or user-to-user interactions. Instead, it serves as a **dynamic UI configuration engine** where the database directly dictates the visual and auditory atmosphere of the frontend.

A core distinct feature is the **Ephemeral Daily Journaling System**. While most projects focus on persistent long-term storage, MoodRooms is designed as a "Daily Companion." It allows users to curate a specific emotional profile for their current day—saving music and quotes that resonate with them in the moment. The journal intentionally resets or refreshes based on the session and date, encouraging users to live in the present and explore new moods every morning, rather than building an infinite social feed.

### Complexity

The technical complexity of MoodRooms is demonstrated through several integrated architectural layers:

1. **Smart Data Grouping & Logic:** I implemented an advanced "Smart Grouping" algorithm in the Django backend. Unlike simple CRUD applications, the system evaluates the user's current session and active mood room. If a user saves a quote and then a track from the same room, the backend intelligently merges these into a single unified `JournalEntry` card instead of creating redundant records. This requires precise state management and database filtering using Django's `now().date()` and `session_key`.

2. **Data-Driven Dynamic Theming:** The application utilizes a "Theming Engine" where CSS variables (gradients, primary/secondary colors, and typography) are stored as model fields. These are injected dynamically into the DOM, allowing the entire application's aesthetic to transform without hardcoded CSS classes. This bridges the gap between the Django ORM and frontend styling in a way not explored in previous course projects.

3. **Asynchronous State Management:** The frontend leverages the **Fetch API** for asynchronous "favoriting" of quotes. Using custom JavaScript and CSRF protection, users can toggle their preferences instantly. The system provides real-time UI feedback while maintaining database integrity without page reloads.

4. **Multimedia Integration:** The project features a custom-built audio playback system. JavaScript handles the mapping of database-stored file paths to the HTML5 Audio API, managing playback states across the room and the journal. The journal cards include embedded audio players, allowing for a seamless re-discovery of the day's saved tracks.

5. **Responsive & Immersive Design:** The UI utilizes a complex mix of **Glassmorphism**, 3D animations (Flashcards), and a custom **Fisher-Yates Shuffle algorithm** for content randomization. The application is fully mobile-responsive, ensuring the sanctuary experience is available on any device.

---

## File Documentation

### Django Application (Backend)

- **`models.py`**: Defines the core data structures: `Mood` (storing UI themes), `Quote`, `Track`, and the reflection-focused `JournalEntry`.
- **`views.py`**: Contains the main application logic:
  - `index`: Renders the entry grid and handles the search engine.
  - `room`: Dynamically generates the immersive environment using mood-specific data.
  - `save_quote` & `save_entry`: Implement the "Smart Grouping" logic to curate the daily journal.
  - `journal`: Handles the session-based retrieval of today's saved moments.
- **`urls.py`**: Maps application routes using human-readable SlugFields for SEO-friendly URLs.
- **`moods.py`**: A specialized idempotent data-seeding script to populate the database while preventing duplicates.

### Templates & Styling

- **`index.html`**: Entry point featuring a responsive mood grid and an integrated search for both moods and tracks.
- **`room.html`**: The primary immersive template. It utilizes dynamic inline CSS variables to set the "vibe" of the room.
- **`journal.html`**: The reflection hub, displaying today's saved quotes and tracks with integrated media players.
- **`styles.css`**: Core stylesheet containing layout logic, 3D flip animations, and responsive design media queries.

### JavaScript (Frontend)

- **`moodRoom.js`**: Controls the audio playback engine, autoplay features, and synchronizes state between the player and the journal forms.
- **`favoriteQuote.js`**: Manages asynchronous communication with the server to save quotes without refreshing.
- **`flashCard.js`**: Implements interactive 3D card-flip animations for the "Inspiration Cards."
- **`utils.js`**: Contains utility functions, including the Fisher-Yates shuffle algorithm for re-randomizing content.

---

## How to Run the Application

1. **Install Dependencies:**  
   Make sure you are in the project root (where `manage.py` is located) and run:

   ```bash
   pip install -r requirements.txt

   ```

2. Database Migrations
   Initialize the database schema by running:

   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

3. Populate Initial Data (Seeding)
   The project includes a custom data-seeding script to populate the rooms, tracks, and quotes automatically. To fill your database, run:

```bash
python manage.py shell

Inside the shell, run:
  from rooms.moods import load_data
  load_data()
  exit()
```

4. Create Administrative Access
   To explore the models through the Django Admin panel, create a superuser:

```bash
python manage.py createsuperuser
```

5. Start the Application

```bash
python manage.py runserver
```

Access the app at http://127.0.0.1:8000/ and the admin panel at http://127.0.0.1:8000/admin/.
