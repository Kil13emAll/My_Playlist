from planner import parse_request
from recommender import recommend_tracks
from ranker import rank_tracks

def run():
    user_input = input("Describe your playlist: ")
    intent = parse_request(user_input)
    candidates = recommend_tracks(intent)
    playlist = rank_tracks(candidates, intent)

    print("\nGenerated Playlist:\n")
    for i, track in enumerate(playlist, 1):
        print(f"{i}. {track['artist']} - {track['title']}")

if __name__ == "__main__":
    run()
