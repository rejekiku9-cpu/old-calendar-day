import os

text = "Old Calendar Day — flip your 2026 calendar back to January 1, look it over, and whisper, 'we made it.'"
if len(text) > 140:
    raise SystemExit("text exceeds 140 characters")
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(text)