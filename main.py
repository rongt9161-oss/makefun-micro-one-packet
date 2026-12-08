import os

# Entry for make.fun: One Packet, One Genius Upgrade.
# Writes exactly one line — the entry — to /output/entry.txt.
LINE = "Fry one egg in the chilli oil from the packet, crack it over the noodles, and finish with a squeeze of lime — the yolk turns the broth silky and the lime wakes the whole bowl up."
# 178 characters — inside the 180 character maximum. One sentence, no trailing newline.

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
