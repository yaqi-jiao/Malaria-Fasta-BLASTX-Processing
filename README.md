# Malaria Fasta & BLASTX Processing

## Project Overview

This project contains a python exercise that processes malaria DNA sequences in FASTA format and corresponding BLASTX results. The goal is to insert protein information from the BLASTX results into the FASTA sequence headers and generate new output files.

Python is used for scripting, and the project includes both full data and small test data for quick verification.

---

## Folder Structure
```
project_root/
│
├── data/ # Original datasets to be analyzed
├── result/ # Output files, including test and full output
├── script/ # Python scripts
├── test_data/ # Test data for rapid testing
├── Running Exercise 1.pdf # Exercise instructions
└── README.md
```


## Usage

### 1. Run the script with test data
```bash
python script/malaria.py test_data/malaria.fna test_data/malaria.blastx.tab result/test_output.txt
```

### 2. Run the script with full data
```bash
python script/malaria.py data/malaria.fna data/malaria.blastx.tab result/full_output.txt
```
1. The output files will be saved in the result/ folder.
2. If the output file already exists, it will be overwritten.
