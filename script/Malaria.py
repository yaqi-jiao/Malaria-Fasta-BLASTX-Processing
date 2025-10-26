#!/usr/bin/env python3

"""
Malaria.py

Author = Yaqi Jiao
Date: 10th, October, 2025

Description:
This python script reads malaria fasta files and blastx results, inserts the related blastx information
to the header of fasta, and write the result into the output file. Minimal testing data is also provided.

Procedure:
1. Evaluate the arguements
2. open and read the blast file, then store each row in a list
3. open and read the fasta file, extract the header
4. find the matched protein information in list, and add it after the header,
if no information matched, keep the original header
5. write the sequence


Usage Example:
python /path/to/malaria.py /path/to/malaria.fna /path/to/malaria.blastx.tab /path/to/output.txt

"""

# import packages and assigning variables
import sys
from pathlib import Path

blastx_result = []  # make a list to store each lines

# Access arguments passed from the command line you write in the terminal
# check we have 4 arguements: the python script, 2 input files and output file
if len(sys.argv) == 4 and Path(sys.argv[1]).is_file() and Path(sys.argv[2]).is_file():
    # sys.argv is a list, use len to make sure the right number of parameters
    # Use Path().is_file to make sure the input files are real files. The number of evaluation depends on the number of input files
    # Q1: why we don't use Path().exist()?
    infile1 = sys.argv[1]
    infile2 = sys.argv[2]
    outfile = sys.argv[
        3
    ]  # the output file don't have to exist, it will be created when the file is open as writeable "w".
else:  # if the input files don't exist, they need to be created
    print("Error! input files do not exist or wrong number of arguments")
    print(
        "You can use our test data: python script/malaria.py test_data/test_data_fna.txt test_data/test_data_blastx.txt result/test_output.txt"
    )
    sys.exit(1)

# open malaria.blastx.tab with a new variable name, save as a list
with open(infile2, "r") as blastx_res:
    header = blastx_res.readline()  # ignore the line of name of columns
    # start reading from the second line
    for line in blastx_res:
        line = line.strip()
        new_line = line.split("\t")  # Q2: can you change "\t" to ","?
        if (
            "null" in new_line
        ):  # filter the line, if there is null, it won't be appended to the list
            continue
        else:
            blastx_result.append(new_line)
# print(f"result: {blastx_result}")

# open malaria.fna with a new variable name, extract and search id in blastx results
with (
    open(infile1, "r") as fasta_file,
    open(outfile, "w") as output_f,
):  # "w" mode will clear all contents, even you are modifying, using "r"
    for line in fasta_file:
        new_header = ""  # prepare an empty variable to store updated header information
        line = line.strip()
        if line.startswith(">"):  # identify the header
            # extract the sequence id
            seq_id = line[1:].split("\t")[0]
            # print(seq_id)  # used to mid-check
            protein_label = (
                ""  # prepare an empty variable to store matched protein information
            )
            for sub_list in blastx_result:
                if seq_id == sub_list[0] and len(sub_list) > 9:
                    protein_label = sub_list[
                        9
                    ]  # extract the protein information and store it in protein_label
                    new_header = (
                        line + "\t" + f"protein= {protein_label}"
                    )  # the header is separated by tab
                    # print(f"it's match!{new_header}")  # used to mid-check

                    break  # if there is a match, break the inner loop, the outer loop will continue to process the next sequence
                    # to avoid repeat write of header information
                else:
                    new_header = line  # If there is no matching header, write the original header
                    # print(f"it's not matching {new_header}")  # used to mid-check
            output_f.write(
                new_header + "\n"
            )  # write header after one round of id search, which can prevent multiple writes

        else:  # write the rest sequence information after the header
            output_f.write(line + "\n")
