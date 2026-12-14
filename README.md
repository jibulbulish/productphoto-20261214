# The Product Photo Prompt Formula

![Python](https://img.shields.io/badge/Python-3-stdlib-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Entry](https://img.shields.io/badge/entry.txt-%E2%89%A4780%20chars-orange)

A reusable fill-in prompt formula plus one filled example that turns any
small product into a studio-quality e-commerce photo. Every photographic
decision — angle, background, lighting, lens, style — is locked as a slot
with a sensible default, so a seller swaps only the product description
(colour + material + detail) and pastes the prompt into an image tool.

## Run

```sh
python3 -P -s main.py
```

Writes the entry to `/output/entry.txt` (or `./entry.txt` locally) and
asserts the 1–780 character gate and the under-120-words brief.
