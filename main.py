import os

ENTRY = (
    "100g coarse coffee (sea-salt grind) + 800g cold water + 0.3g salt (1:8). "
    "Stir 10s, steep 16h@20C, paper-filter, never squeeze. "
    "Dilute 1:2 concentrate:water. Salt cuts bitterness."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
