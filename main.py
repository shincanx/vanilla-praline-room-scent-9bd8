import os

ENTRY = """Toasted Praline Vanilla-Coffee Room Scent
Ingredients: 600ml water; 18g whole coffee beans; 12g chopped hazelnuts; 4g cacao nibs; 1 split vanilla pod, seeds scraped in; 6g light brown sugar; 2g orange zest; 0.5g fine salt.
1. Toast coffee, hazelnuts and cacao in a dry pan over medium heat for 90 seconds, shaking, until fragrant, not smoking.
2. Add the rest. Heat to 78C; hold uncovered at 72-78C for 25 minutes, never boiling. Top up with 100ml hot water at minute 15.
3. Rest 5 minutes off heat, then use the lowest heat while scenting the room.
Scent: praline and espresso softened by vanilla cream; cacao deepens both, salt tames bitterness, and orange lifts the finish so nothing dominates.
Room scent only, never on skin; do not drink. Ventilate if too strong; discard once cool."""

out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
