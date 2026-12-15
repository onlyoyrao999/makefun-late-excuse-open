import os

LINE = "Sorry I'm late — I got stuck in traffic, then realized I was traffic: the exact car everyone behind me was honking about."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
