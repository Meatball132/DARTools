# DAR Unpack
# A tool that extracts "dar" files from BIT.TRIP COMPLETE on the Wii
# Copyright (C) 2026 Meatball132

# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at https://mozilla.org/MPL/2.0/.

import sys
import codecs
import os
from pathlib import Path

def main():
    try:
        arg = str(sys.argv[1])
        input_file = arg
    except:
        print(f"Usage: {sys.argv[0]} input_file")
        return
    
    # Read input file into byte array
    try:
        with open(input_file, "rb") as dar_file:
            dar_data = bytearray(dar_file.read())
    except:
        print("File could not be opened")
        return
    
    # Determine offset of file table
    file_table_offset = int.from_bytes(dar_data[-4:], "big")
    
    # Decode the file table into an iterator of the lines
    lines_iter = iter_file_table_lines(dar_data, file_table_offset)
    
    # The table starts with the number of lines so we know how many times to iterate
    for _ in range(int(next(lines_iter))):
        # Each line lists the filename, size, and offset of each file, so let's first separate these
        line = next(lines_iter)
        filename, size_str, offset_str = line.split(" ")

        file_path = os.path.split(filename)
        file_size = int(size_str)
        file_offset = int(offset_str)

        # Write output file
        print(f"{filename:<60} Size={hex(file_size):<8} Offset={file_offset:#x}")
        root_dir = input_file.replace(".dar", "")
        Path(root_dir, file_path[0]).mkdir(parents=True, exist_ok=True)
        out_filename = Path(root_dir, filename)
        try:
            with open(out_filename, "wb") as out_file:
                out_file.write(dar_data[file_offset:file_offset + file_size])
        except:
            print(f"Couldn't create file {out_filename}")

def iter_file_table_lines(data, start_offset):
    offs = start_offset
    decoder = codecs.getincrementaldecoder("utf-8")()

    line = ""
    while offs < len(data):
        line += decoder.decode(data[offs:offs + 1])
        offs += 1

        if "\n" in line:
            line_split = line.split("\n")
            yield from line_split[:-1]
            line = line_split[-1]

main()