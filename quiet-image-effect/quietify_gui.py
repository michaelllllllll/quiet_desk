#!/usr/bin/env python3
"""
quietify_gui.py

This module provides a simple graphical user interface (GUI) for the
quietify utility.  It allows a user to select an image file from their
filesystem and applies the quiet effect as defined in `quietify.py`.
The processed image is saved alongside the original, with `_quiet`
appended to the base filename.

To run the GUI, execute this file with Python:

    python quietify_gui.py

The user will be presented with a window containing a button to
choose an image.  Once an image is selected, the script applies the
quiet effect and reports where the processed file has been saved.  The
script uses the default parameters defined in `quietify.py`.  For more
advanced control over kernel size, saturation and brightness, use the
command‑line interface in `quietify.py`.

Note: This GUI uses Tkinter, which is included with standard Python
distributions on most platforms.  If you're running Python on a
platform without a native windowing system (e.g. a headless Linux
server), the GUI may not function.
"""

import os
import tkinter as tk
from tkinter import filedialog, messagebox

try:
    # Import from quietify.py in the same directory
    from quietify import quietify_file
except ImportError:
    # Fallback: adjust sys.path if run from a different working directory
    import sys
    current_dir = os.path.dirname(os.path.abspath(__file__))
    sys.path.append(current_dir)
    from quietify import quietify_file  # type: ignore


def select_image_and_process() -> None:
    """Prompt the user to choose an image file and apply the quiet effect.

    The function opens a file selection dialog, then calls
    `quietify_file` on the chosen path.  The output file is saved
    automatically; on success, a message box displays the output path.
    If an exception occurs, an error dialog is shown.
    """
    filetypes = [
        ("Image files", "*.jpg *.jpeg *.png *.bmp *.tiff *.tif"),
        ("All files", "*.*"),
    ]
    input_path = filedialog.askopenfilename(
        title="Select an image", filetypes=filetypes
    )
    if not input_path:
        return  # User cancelled
    try:
        _, output_path = quietify_file(input_path)
        messagebox.showinfo(
            "Success",
            f"The quiet image has been saved to:\n{output_path}",
        )
    except Exception as exc:
        messagebox.showerror(
            "Error", f"An error occurred while processing the image:\n{exc}"
        )


def main() -> None:
    """Launch the GUI application."""
    root = tk.Tk()
    root.title("Quiet Image Effect")
    root.resizable(False, False)
    root.geometry("400x180")

    title_label = tk.Label(
        root,
        text="Quiet Image Effect",
        font=("Arial", 16, "bold"),
    )
    title_label.pack(pady=20)

    instruction_label = tk.Label(
        root,
        text="Select an image file to apply the quiet effect.",
        font=("Arial", 10),
    )
    instruction_label.pack(pady=5)

    select_button = tk.Button(
        root,
        text="Choose Image",
        command=select_image_and_process,
        width=20,
        height=2,
    )
    select_button.pack(pady=20)

    # Start the Tkinter event loop
    root.mainloop()


if __name__ == "__main__":
    main()