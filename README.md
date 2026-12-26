# MP049 - Character Encoding Explorer

FEE 3131 Module 5: Text as numbers: ASCII and UTF-8

## What this project does
Shows how many bytes different kinds of text take in UTF-8, using samples in English, Kiswahili, Kiswahili with accents, and emoji.

For each sample, main.py prints the code point and UTF-8 bytes for every character, total bytes, average bytes per character, and a list of non-ASCII characters. It also handles a file saved in the wrong encoding, compares UTF-8 with UTF-16, and makes a bar plot saved as plot.png.

## Hand-checked tests
- A is code point 65 and 1 byte in UTF-8
- é is code point 233 and 2 bytes in UTF-8

## How to run
Install matplotlib, then run: python main.py

## Findings
English and normal Kiswahili are about 1.00 byte per character because they use ASCII letters. Accents like é cost 2 bytes, and emoji cost 3 to 4 bytes each, so the emoji sample has the highest average. UTF-8 is efficient because it only uses more bytes for characters that need them, while UTF-16 uses at least 2 bytes for every character.
