# Digitizer

Turn images into text-based artwork with Python and Pillow. Digitizer samples an image, maps each pixel's brightness to a character, and draws the resulting character grid as a new image.

## Preview

![Digitizer demo preview](preview/cat.jpg)

## Highlights

- Batch-process images placed in `inputs/`.
- Convert images to grayscale and increase contrast before rendering.
- Map sampled brightness values to a dark-to-light ASCII character ramp.
- Save converted images to `outputs/` while preserving their filenames.
- Includes additional image helpers for contrast, rotation, thumbnails, square crops, and watermarks.

## How it works

When run, `process.py` finds files in `inputs/`, opens each image, converts it to ASCII-style artwork, and saves the result under `outputs/`. The conversion samples the image at a 10-pixel interval, adjusts contrast, and uses IBM Plex Mono to render the selected characters.

## Requirements

- Python 3
- Pillow
- The included `ibm-plex-mono.ttf` font file

## Getting started

Create and activate a virtual environment, then install Pillow:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install Pillow
```

> The converted images will be written to `outputs/`. The script creates this directory if it does not already exist. Existing output files with matching names are replaced when the script saves new results.

## Project structure

```text
digitizer/
├── inputs/              # Source images to process
├── outputs/             # Generated artwork (created/updated by the script)
├── ibm-plex-mono.ttf    # Font used to draw the characters
├── process.py           # Digitizer class and batch-processing entry point
├── .gitignore           # Excludes the virtual environment and generated/local files
└── README.md
```

## Available helpers include:

| Method | Purpose |
| --- | --- |
| `adjust_contrast(amount=1.5)` | Adjust image contrast. |
| `make_grayscale()` | Convert the image to grayscale. |
| `make_upside_down()` | Rotate the image by 180 degrees. |
| `make_thumbnail_size(size=(128, 128))` | Resize the image to fit within the requested dimensions. |
| `make_square(size=200)` | Center-crop and resize to a square. |
| `add_watermark()` | Draw the sample watermark using the included font. |
| `convert_to_ascii()` | Render the image as character-based artwork. |
| `save(output_filepath)` | Save the current image to a path. |

## Notes

- Run the command from the project root so the `inputs/` directory and font file can be found.
- Keep the font file beside `process.py`; the renderer loads it by filename.
- The default batch flow processes files directly inside `inputs/` (not nested folders).
- Generated files in `outputs/` are local build results and are excluded from version control.
