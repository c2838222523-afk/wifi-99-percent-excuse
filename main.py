import os

LINE = "You've let your cat sleep on me for 99 nights; at 99% she rolled onto my power button. Blame the warm one."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
