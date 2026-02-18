import sys
import re

def parse_fasta(file_path):
try:
with open(file_path, 'r') as f:
lines = f.readlines()
seq = []
header = ""
for line in lines:
line = line.strip()
if line.startswith(">"):
header = line
else:
seq.append(line)
return "".join(seq).upper(), header
except FileNotFoundError:
sys.exit(1)

def parse_markers(file_path):
marker_map = {}
try:
with open(file_path, 'r') as f:
for line in f:
if "---" in line or not line.strip() or line.startswith("| Category"):
continue
parts = [p.strip() for p in line.split('|') if p.strip()]
if len(parts) >= 2:
name = parts[1]
desc = parts[2]
match = re.search(r'([ATGC]{4,})', desc)
if match:
seq = match.group(1)
marker_map[name] = seq
except FileNotFoundError:
sys.exit(1)
return marker_map

def parse_design(file_path):
required_features = set()
try:
with open(file_path, 'r') as f:
for line in f:
line = line.strip()
if not line or line.startswith("*") or line.startswith("Multiple_Cloning"):
continue
if ',' in line:
parts = line.split(',')
feature_name = parts[1].strip()
required_features.add(feature_name)
except FileNotFoundError:
sys.exit(1)
return required_features

def find_ori_minimum_skew(dna_sequence):
skew = 0
min_skew = 0
min_index = 0
for i, base in enumerate(dna_sequence):
if base == 'G':
skew += 1
elif base == 'C':
skew -= 1
if skew < min_skew:
min_skew = skew
min_index = i
return min_index

def main():
fasta_file = "pUC19.fa"
design_file = "Design_pUC19.txt"
markers_file = "markers.tab"
output_file = "Output.Fa"

original_seq, header = parse_fasta(fasta_file)
marker_db = parse_markers(markers_file)
design_specs = parse_design(design_file)

ori_index = find_ori_minimum_skew(original_seq)
ori_start = max(0, ori_index - 100)
ori_end = min(len(original_seq), ori_index + 100)
ori_sequence = original_seq[ori_start:ori_end]

final_seq = original_seq
for marker_name, seq_pattern in marker_db.items():
if seq_pattern in final_seq:
if marker_name not in design_specs:
loc = final_seq.find(seq_pattern)
if not (ori_start <= loc <= ori_end):
final_seq = final_seq.replace(seq_pattern, "")

with open(output_file, 'w') as f:
f.write(f">New_Plasmid_ORI_at_{ori_index} [Derived from {header[1:]}]\n")
for i in range(0, len(final_seq), 70):
f.write(final_seq[i:i+70] + "\n")

print(f"ORI Sequence: {ori_sequence}")
print(f"\n[7] SUCCESS: File saved to '{output_file}'")

if __name__ == "__main__":
main()