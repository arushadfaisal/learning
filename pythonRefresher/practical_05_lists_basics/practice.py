# PRACTICAL 05: Music Playlist Manager (Lists: Adding, Removing & Slicing)
# Run this file anytime to check your progress:
#   py practice.py

SAMPLE_PLAYLIST = ["Starboy", "Blinding Lights", "Levitating", "As It Was", "Espresso"]


# TODO 1: Add one song to the front ("Up Next") and one song to the end
#   - Step A: Make a copy first: `updated = playlist.copy()`
#   - Step B: Use `updated.insert(0, play_next)` to put `play_next` at index 0
#   - Step C: Use `updated.append(add_to_end)` to put `add_to_end` at the end
#   - Step D: Return `updated`
def queue_songs(playlist, play_next, add_to_end):
    # Your code here...

    updated = playlist.copy()

    updated.insert(0, play_next)
    updated.append(add_to_end)

    return updated


# TODO 2: Safely remove a song without crashing if it isn't in the playlist
#   - Step A: Make a copy: `updated = playlist.copy()`
#   - Step B: Check `if song_to_remove in updated:`
#   - Step C: Call `updated.remove(song_to_remove)` inside the `if`
#   - Step D: Return `updated`
def safe_remove_song(playlist, song_to_remove):
    # Your code here...

    updated = playlist.copy()

    if song_to_remove in updated:
        updated.remove(song_to_remove)

    return updated


# TODO 3: Grab the Top 3 songs and the very last song
#   - Step A: If `len(playlist) == 0`, return `[[], None]`
#   - Step B: Slice the first 3 songs using `playlist[:3]`
#   - Step C: Grab the last song using `playlist[-1]`
#   - Step D: Return `[top_three, last_song]`
def get_top_three_and_last(playlist):
    # Your code here...

    if len(playlist) == 0:
        return [[], None]

    top_three = playlist[:3]
    last_song = playlist[-1]

    updated = [top_three, last_song]

    return updated


# =====================================================================
# SELF-CHECK RUNNER (Do not edit below this line)
# =====================================================================
if __name__ == "__main__":
    print("=== Practical 05: Music Playlist Manager ===")

    checks = [
        (
            "TODO 1 (queue_songs)",
            queue_songs(["Song B", "Song C"], "Song A", "Song D"),
            ["Song A", "Song B", "Song C", "Song D"],
        ),
        (
            "TODO 2a (remove existing song)",
            safe_remove_song(["Song A", "Song B", "Song C"], "Song B"),
            ["Song A", "Song C"],
        ),
        (
            "TODO 2b (remove missing song safely)",
            safe_remove_song(["Song A", "Song B"], "Unknown Song"),
            ["Song A", "Song B"],
        ),
        (
            "TODO 3a (top 3 and last)",
            get_top_three_and_last(SAMPLE_PLAYLIST),
            [["Starboy", "Blinding Lights", "Levitating"], "Espresso"],
        ),
        (
            "TODO 3b (empty playlist)",
            get_top_three_and_last([]),
            [[], None],
        ),
    ]

    passed = 0
    for label, actual, expected in checks:
        if actual == expected:
            print(f"[PASS] {label} -> {actual!r}")
            passed += 1
        else:
            print(f"[TODO] {label} -> expected {expected!r}, got {actual!r}")

    print(f"\nScore: {passed}/{len(checks)} passed.")
