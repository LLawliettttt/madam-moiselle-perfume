# Madam Moiselle Perfume — DIY Recipe Writer

A tiny deterministic Python program that writes a short DIY recipe for
Madam Moiselle perfume (inspired by its public aroma notes) to
`/output/entry.txt`.

## How it works

Run `python3 main.py`. The program writes one fixed recipe text (275
characters, plain UTF-8, no trailing newline) to `/output/entry.txt`.
It creates `/output` only if it does not exist yet and never deletes or
recreates it. Running it again produces the exact same file.
