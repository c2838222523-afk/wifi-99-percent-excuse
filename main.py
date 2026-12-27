import os

LINE = "You've let your cat sleep on me every night for months, so when your download hit 99% she rolled onto my power button and disconnected us both."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
