import csv

# --- Input file paths ---
english_tsv = "SimLex-999.txt"   # your SimLex-style file
greek_csv = "greek-index.csv"       # your Greek pairs file
output_tsv = "SimLex-999-greek-index.txt"

# --- Step 1: Load English word pairs in order ---
english_pairs = []
with open(english_tsv, "r", encoding="utf-8") as f:
    reader = csv.DictReader(f, delimiter="\t")
    for row in reader:
        english_pairs.append((row["word1"], row["word2"], row["POS"]))

# --- Step 2: Load Greek CSV and convert PoS labels ---
pos_map = {"adjectives": "A", "nouns": "N", "verbs": "V"}

greek_dict = {}
with open(greek_csv, "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        pos = pos_map.get(row["PoS"].strip(), "")
        eng1, eng2 = row["ENG 1"].strip(), row["ENG 2"].strip()
        gr1, gr2 = row["GR 1"].strip(), row["GR 2"].strip()
        # Store Greek words keyed by English pair (order-insensitive)
        greek_dict[(eng1.lower(), eng2.lower())] = (gr1, gr2, pos)
        greek_dict[(eng2.lower(), eng1.lower())] = (gr2, gr1, pos)

# --- Step 3: Match and reorder according to English list ---
greek_output = []

for w1, w2, pos in english_pairs:
    key = (w1.lower(), w2.lower())
    if key in greek_dict:
        gr1, gr2, gr_pos = greek_dict[key]
        greek_output.append((gr1, gr2, gr_pos))
    else:
        greek_output.append(("", "", pos))  # no match found

# --- Step 4: Write formatted Greek TSV ---
with open(output_tsv, "w", encoding="utf-8", newline="") as f:
    writer = csv.writer(f, delimiter="\t")
    writer.writerow(["word1", "word2", "POS"])
    writer.writerows(greek_output)

print(f"✅ Greek list formatted and saved to {output_tsv}")
