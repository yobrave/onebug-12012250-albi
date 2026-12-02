import os

LINE = (
    "I missed standup because my password manager locked me out for typing "
    "my password with too much confidence, and honestly I respect its commitment."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as fh:
    fh.write(LINE.strip())
