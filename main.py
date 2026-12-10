import os

TEXT = "My battery said 1%, my courage said screenshot the boarding pass, and both were wrong."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
