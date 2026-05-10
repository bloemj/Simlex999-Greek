import csv

# --- Input and output file names ---
values_file = "greek-values-test.csv"
index_file = "SimLex-999-greek-index.txt"
output_file = "SimLex-999-greek.txt"

# --- Step 1: Read the file with values ---
values_dict = {}
with open(values_file, "r", encoding="utf-8") as f:
    reader = csv.DictReader(f, delimiter="\t")
    for row in reader:
        w1, w2 = row["word1"].strip(), row["word2"].strip()
        val = row["SimLex999"].strip()
        # store both (w1,w2) and (w2,w1) to allow for reversed matching
        values_dict[(w1, w2)] = val
        values_dict[(w2, w1)] = val

# --- Step 2: Read index file and merge values ---
merged_rows = []
with open(index_file, "r", encoding="utf-8") as f:
    reader = csv.DictReader(f, delimiter="\t")
    for row in reader:
        w1, w2, pos = row["word1"].strip(), row["word2"].strip(), row["POS"].strip()
        value = values_dict.get((w1, w2), "")
        merged_rows.append((w1, w2, value, pos))

# --- Step 3: Write output TSV ---
with open(output_file, "w", encoding="utf-8", newline="") as f:
    writer = csv.writer(f, delimiter="\t")
    writer.writerow(["word1", "word2", "SimLex999", "POS"])
    writer.writerows(merged_rows)

print(f"✅ Merged file written to {output_file}")
