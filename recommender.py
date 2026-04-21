from catalog import CATALOG

def recommend_tracks(intent):
    results = []
    for track in CATALOG:
        if any(word in intent["text"] for word in track["tags"]):
            results.append(track)
    return results if results else CATALOG
