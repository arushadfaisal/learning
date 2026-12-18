# Practical 05: Music Playlist Manager (Lists: Adding, Removing & Slicing)

In Python, an ordered collection of items is called a **`list`** (just like an Array in JavaScript). Lists can grow, shrink, and be sliced with the exact same `[start:stop]` syntax you learned on strings!

---

## Quick Cheat Sheet

### 1. Creating & Reading a List
```python
songs = ["Starboy", "Blinding Lights", "Levitating"]
print(len(songs))        # 3
print(songs[0])          # "Starboy" (first item)
print(songs[-1])         # "Levitating" (last item)
print(songs[:2])         # ["Starboy", "Blinding Lights"] (first 2 items)
```

### 2. Adding & Removing Items
```python
copy = songs.copy()              # Makes a shallow copy so we don't mutate the original!
copy.append("Espresso")          # Adds to the END (like .push() in JS)
copy.insert(0, "Intro")          # Inserts at index 0 (the very front!)

if "Starboy" in copy:            # Check before removing so Python doesn't throw ValueError!
    copy.remove("Starboy")
```

---

## Your Mission (`practice.py`)

- **TODO 1 (`queue_songs`)**: Copy `playlist`, `.append(last_song)` to the end, `.insert(0, play_next)` at the front, and return the new list.
- **TODO 2 (`safe_remove_song`)**: Copy `playlist`, check `if song_to_remove in updated:`, remove it if present, and return the updated list.
- **TODO 3 (`get_top_three_and_last`)**: Return a dictionary or list summary? Even simpler: return `[playlist[:3], playlist[-1]]` (or when `playlist` is empty, return `[[], None]`).

---

## Run & Check Your Work

```powershell
py practice.py
```
