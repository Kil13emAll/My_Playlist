# Playlist AI Agent

An AI-powered music curation agent designed to create playlists that feel intentional, niche, and emotionally accurate instead of generic.

This system focuses on taste, subculture awareness, and deep cuts rather than just popularity.

---

## Core Idea

Most playlist systems give you the same obvious songs.

This project does the opposite.

It interprets user intent and builds playlists that understand:
- mood
- era
- genre
- subculture
- depth of taste

---

## Example Request

"Make me a 90s alternative playlist with deep cuts, a little grunge, and nothing obvious"

Instead of:
- Smells Like Teen Spirit
- Black Hole Sun

You get:
- Alice in Chains — Rotten Apple
- Stone Temple Pilots — Lounge Fly
- Pixies — Gouge Away
- Hum — Stars
- Failure — Stuck On You

---

## How It Works

1. Planner  
Converts user input into structured intent

2. Recommender  
Pulls candidate tracks from a music knowledge base

3. Ranker  
Scores tracks based on:
- relevance
- obscurity
- mood fit
- variety

4. Output  
Returns a curated playlist

---

## Project Structure

playlist-ai-agent/
│
├── app.py
├── models.py
├── planner.py
├── recommender.py
├── ranker.py
├── catalog.py
└── README.md

---

## Running It

python app.py

Then enter a request like:
"dark feminine late night playlist with trip hop and haunting vocals"

---

## Future Improvements

- Expand music knowledge base
- Add AI language model integration
- Add playlist explanations
- Web interface
- Export to platforms (optional)

---

## Philosophy

A good playlist is not just correct.

It feels right.

This project is about building something that understands that difference.
