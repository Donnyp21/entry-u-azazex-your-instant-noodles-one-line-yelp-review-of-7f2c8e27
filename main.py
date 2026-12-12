import os

LINE = "★★★☆☆ Torn open with his teeth at 2:07am, boiled half-awake, slurped through a ranked match he still lost — feral, loyal, weirdly tender."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
