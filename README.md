# DARTools
Tools for extracting and creating files in the "dar" format from BIT.TRIP COMPLETE for the Wii.

## DAR Files
BIT.TRIP COMPLETE is a retail collection of the original six BIT.TRIP games for the Wii on one disc. Each game, as well as the game selection menu, has a corresponding file with the extension ".dar" (presumably "data archive"), which contains most of the assets for that game. This format does not appear in any other BIT.TRIP game, port, or collection.

## Usage
This repository contains two Python scripts. To use them, you need a recent version of [Python 3](https://www.python.org/downloads/).
### dar_unpack.py
This script extracts the files inside a DAR file to a folder.

Windows: `py -3 dar_unpack.py input_file`

Linux/macOS: `python3 dar_unpack.py input_file`

### dar_pack.py
This script packs the contents of a directory into a DAR file.

Windows: `py -3 dar_pack.py input_dir`

Linux/macOS: `python3 dar_pack.py input_dir`

Note that repacking an original DAR using this tool will *not* result in a 1:1 identical file, because the metadata about each file inside was originally written in an unordered manner. This tool writes them in order, alphabetically, based on filename (same order as the actual file data itself).

## License
DARTools is released under the Mozilla Public License (MPL) version 2.0. See the LICENSE.txt file in this repository for full details.

<sub>Copyright © 2026 Meatball132</sub>