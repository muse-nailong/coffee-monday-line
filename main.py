import os

ENTRY = "I'm not slow, I'm buffering your personality — even I need a minute before facing you uncaffeinated on a Monday."

assert len(ENTRY) <= 160
assert "\n" not in ENTRY

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")

print(ENTRY)
