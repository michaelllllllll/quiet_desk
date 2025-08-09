# Quiet Image Effect

This repository contains a small Python utility for applying a muted,
unfocused effect to images.  We call this the **"quiet" effect**, as
it softens colours, darkens the scene, and introduces a gentle motion
blur to create a calm, subdued atmosphere.  The effect is inspired by
the request to make photos "quiet" by muting colours and blurring
details, and can be applied to any image file supported by Pillow.

## Features

- Reduce colour saturation to give your images a softer, more pastel look.
- Lower brightness to tone down highlights and bring out moodier tones.
- Apply a directional motion blur using OpenCV to gently smear details
  and remove harsh lines.
- Command‑line interface for quick processing of individual files.
- Minimal dependencies: only Pillow, NumPy and OpenCV.

## Requirements

- Python 3.7 or newer
- [Pillow](https://python-pillow.org/) for image I/O
- [NumPy](https://numpy.org/) for numerical operations
- [OpenCV](https://opencv.org/) for image processing

These dependencies are listed in `requirements.txt` and can be
installed via pip:

```sh
pip install -r requirements.txt
```

## Usage

The main entry point is `quietify.py`.  Pass an input image and an optional
output path:

```sh
python quietify.py path/to/input.jpg path/to/output.jpg
```

If the output path is omitted, a new file with `_quiet` appended to the
original filename will be created in the same directory.

You can customise the effect by adjusting the motion blur kernel size
and the saturation/brightness scales:

```sh
python quietify.py input.jpg output.jpg --kernel-size 21 --sat-scale 0.6 --bright-scale 0.7
```

* `--kernel-size` controls the length of the motion blur.  It must be an odd
  positive integer; larger values yield a stronger blur.
* `--sat-scale` scales the saturation channel in HSV colour space.  Values less
  than 1.0 reduce saturation (muting colours), while values greater than 1.0
  would boost saturation (not recommended for a quiet effect).
* `--bright-scale` scales the brightness (value) channel.  Values less than
  1.0 darken the image.

## Repository Structure

- `quietify.py` — Command-line script and library functions for applying the effect.
- `quietify_gui.py` — A simple Tkinter-based GUI that lets you choose an image
  file and applies the quiet effect with default settings.  Run it with
  `python quietify_gui.py` on a system with a graphical interface.
- `README.md` — This documentation.
- `requirements.txt` — Python package requirements.
- `.gitignore` — Ignore common build artefacts and virtual environment folders.

## Licence

This project is licensed under the MIT Licence.  See the `LICENSE` file
for details.