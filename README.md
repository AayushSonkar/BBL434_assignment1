
## 🚀 Key Features

* **ORI Identification:** Locates the Origin of Replication by calculating the cumulative GC-skew minimum.
* **Intelligent Scrubbing:** Automatically removes DNA markers (like restriction sites or specific motifs) if they are not listed in your design requirements.
* **Preservation Logic:** Ensures that essential sequences within the ORI region are never accidentally deleted, maintaining the plasmid's viability.
* **FASTA Formatting:** Outputs the refined sequence in a standardized 70-character width FASTA format.

---

## 🛠 How It Works

### 1. The GC-Skew Algorithm

The script identifies the ORI by calculating the "Minimum Skew." In many prokaryotic genomes, the point where the DNA skew (the difference between Guanine and Cytosine) reaches its minimum often corresponds to the start of replication.

The cumulative skew is calculated as follows:

* **+1** for every **G** encountered.
* **-1** for every **C** encountered.

### 2. Decision Logic

The script cross-references three input files to decide which sequences stay and which go:

* **`markers.tab`**: A database of known sequences/motifs.
* **`Design_pUC19.txt`**: Your "Keep List." If a marker is here, it won't be deleted.
* **The ORI Buffer**: A ±100 base-pair window around the minimum skew index is protected to ensure replication machinery remains intact.

---

## 📋 File Requirements

To run the script, ensure the following files are in the working directory:

| File | Description | Format |
| --- | --- | --- |
| `pUC19.fa` | The raw DNA sequence of the plasmid. | FASTA |
| `markers.tab` | A table containing marker names and their DNA sequences. | Pipe-delimited (`|`) |
| `Design_pUC19.txt` | A list of features you wish to retain in the final design. | Comma-separated or Tagged |

---

## 💻 Usage

1. **Prepare your environment:** Ensure you have Python 3.x installed. No external libraries are required (uses `sys` and `re`).
2. **Run the script:**
```bash
python plasmid_scrub.py

```


3. **Check the Output:** The refined sequence will be saved as `Output.Fa`.

