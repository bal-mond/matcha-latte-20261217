import os

ENTRY = """ICED MATCHA LATTE (1 glass, ~240g)
2g ceremonial matcha, sifted
30g water at 75°C
120g cold whole milk (or oat)
8g honey or sugar syrup
80g ice

Whisk matcha and water in a fast W motion for 20 seconds until glossy, no clumps. Fill a glass with ice, add milk and honey, stir once. Pour matcha slowly over a spoon's back so it floats in a green layer; stir before drinking.
Tip: water over 80°C turns matcha bitter — 75°C at a 1:15 matcha-to-water ratio keeps it sweet and vivid.
"""

os.makedirs('/output', exist_ok=True)
with open('/output/entry.txt', 'w', encoding='utf-8') as f:
    f.write(ENTRY)
