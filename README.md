Playlist AI Agent

An AI-powered agent that creates curated playlists based on user intent, mood, genre, and vibe.

This project is an experimental system designed to translate natural language requests into structured playlist outputs using a simple agent pipeline.

---

What It Does

You give it a request like:

«"Make me a dark, feminine, late-night drive playlist with 90s trip hop and haunting vocals"»

And it will:

- Interpret the intent
- Break it into structured attributes (mood, genre, tempo, era)
- Pull from a music catalog
- Rank tracks based on relevance
- Output a curated playlist

---

Project Structure

playlist-ai-agent/
│
├── app.py                 # CLI entry point
├── models.py              # Data models for playlist and tracks
├── planner.py             # Parses user input into structured intent
├── recommender.py         # Selects candidate tracks
├── ranker.py              # Scores and sorts tracks
├── catalog.py             # Sample music dataset
├── test_agent.py          # Basic test file
└── README.md              # You are here

---

How It Works

The system follows a simple agent pipeline:

1. Planner
   
   - Converts user request into structured data

2. Recommender
   
   - Filters and retrieves matching tracks

3. Ranker
   
   - Scores tracks based on relevance and vibe

4. Output
   
   - Returns an ordered playlist

---

Getting Started

1. Clone the repo

git clone https://github.com/YOUR_USERNAME/playlist-ai-agent.git
cd playlist-ai-agent

2. Run the agent

python app.py

3. Enter a prompt

Example:

Create a high-energy workout playlist with aggressive hip hop and fast tempo

---

Future Improvements

- Spotify API integration for real track data
- OpenAI integration for better natural language understanding
- Playlist export to Spotify / Apple Music
- Web UI for easier interaction
- User memory and personalization

---

Why This Exists

This started as a simple idea:

Music is one of the strongest emotional anchors we have…
so why are playlists still mostly manual or algorithmically bland?

This project explores how AI can better understand intent instead of just matching keywords.

---

Status

Early prototype
Built for experimentation and expansion

---

Author

Created by Annie
Because normal playlists are boring and life is too short for bad music
