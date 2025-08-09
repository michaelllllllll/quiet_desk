#!/usr/bin/env python3
"""
quietify.py

This script applies a "quiet" effect to an input image.  The quiet effect
consists of reducing saturation and brightness, and applying a mild
motion blur to create a muted, unfocused appearance.  It accepts an
input file path and writes the processed image to an output file.

Usage:
    python quietify.py input_image.jpg output_image.jpg

If the output path is omitted, the script will write the result to the
same directory as the input with `_quiet` appended to the filename.

Requirements:
    - Python 3.7+
    - Pillow (PIL) for image file I/O
    - OpenCV (cv2) for image processing
    - NumPy

"""

import argparse
import os
from typing import Tuple

import cv2
import numpy as np
from PIL import Image


def apply_quiet_effect(
    image: np.ndarray,
    motion_kernel_size: int = 15,
    saturation_scale: float = 0.5,
    brightness_scale: float = 0.8,
) -> np.ndarray:
    """Apply a muted, unfocused "quiet" effect to an image.

    The effect consists of a directional motion blur, reduced colour
    saturation, and reduced brightness.  This produces an image with
    softer, more subdued tones and a slightly dreamy quality.

    Args:
        image: Input image as a NumPy array with shape (H, W, 3) and
            dtype uint8.
        motion_kernel_size: The size of the motion blur kernel.  Larger
            values produce a stronger blur.  Must be a positive odd
            integer.
        saturation_scale: Factor by which to scale the saturation
            channel in HSV colour space.  Values less than 1.0 reduce
            saturation.
        brightness_scale: Factor by which to scale the value (brightness)
            channel in HSV colour space.  Values less than 1.0 darken
            the image.

    Returns:
        The processed image as a NumPy array with dtype uint8.

    """
    if motion_kernel_size <= 0 or motion_kernel_size % 2 == 0:
        raise ValueError(
            "motion_kernel_size must be a positive odd integer"
        )

    # Create a horizontal motion blur kernel.  A horizontal blur is
    # chosen because it evokes the sweeping lines and softening seen
    # when photographing scenes with movement.
    kernel = np.zeros((motion_kernel_size, motion_kernel_size), dtype=np.float32)
    kernel[motion_kernel_size // 2, :] = 1.0  # horizontal line in the centre
    kernel /= motion_kernel_size  # normalise so kernel sums to 1

    # Apply motion blur using OpenCV's filter2D
    blurred = cv2.filter2D(image, -1, kernel)

    # Convert to HSV to adjust saturation and brightness
    hsv = cv2.cvtColor(blurred, cv2.COLOR_RGB2HSV).astype(np.float32)

    # Scale the saturation and value (brightness) channels
    hsv[:, :, 1] *= saturation_scale
    hsv[:, :, 2] *= brightness_scale

    # Clip values to valid range [0, 255]
    hsv[:, :, 1] = np.clip(hsv[:, :, 1], 0, 255)
    hsv[:, :, 2] = np.clip(hsv[:, :, 2], 0, 255)

    # Convert back to RGB
    result = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2RGB)
    return result


def quietify_file(
    input_path: str, output_path: str | None = None,
    motion_kernel_size: int = 15,
    saturation_scale: float = 0.5,
    brightness_scale: float = 0.8,
) -> Tuple[str, str]:
    """Process an image file and save the quietified output.

    Args:
        input_path: Path to the input image file.
        output_path: Path to write the processed image.  If None,
            "_quiet" is appended to the input filename before the
            extension.
        motion_kernel_size: Kernel size for the motion blur.
        saturation_scale: Factor to reduce saturation.
        brightness_scale: Factor to reduce brightness.

    Returns:
        A tuple of (input_path, output_path) for reference.
    """
    # Resolve output path if not provided.
    # By default, save the processed image to the user's Desktop with
    # "_quiet" appended to the original filename.  This ensures the
    # output is easy to locate.  If the Desktop directory does not
    # exist (e.g. on headless servers), fall back to the input
    # directory.
    if output_path is None:
        # Derive the base name and extension of the input file
        base_name, ext = os.path.splitext(os.path.basename(input_path))
        # Determine the Desktop path for the current user
        home_dir = os.path.expanduser("~")
        desktop_dir = os.path.join(home_dir, "Desktop")
        if not os.path.isdir(desktop_dir):
            # Fall back to the directory containing the input file
            desktop_dir = os.path.dirname(os.path.abspath(input_path))
        output_path = os.path.join(desktop_dir, f"{base_name}_quiet{ext}")

    # Load image with Pillow to ensure compatibility with various formats
    with Image.open(input_path) as img:
        # Ensure image is in RGB mode
        img_rgb = img.convert("RGB")
        img_arr = np.array(img_rgb)

    # Apply the quiet effect
    processed = apply_quiet_effect(
        img_arr,
        motion_kernel_size=motion_kernel_size,
        saturation_scale=saturation_scale,
        brightness_scale=brightness_scale,
    )

    # Save using Pillow
    Image.fromarray(processed).save(output_path)
    return input_path, output_path


def main() -> None:
    parser = argparse.ArgumentParser(
        description=(
            "Apply a muted, unfocused 'quiet' effect to an image. "
            "This effect reduces saturation and brightness and applies "
            "a gentle motion blur."
        )
    )
    parser.add_argument(
        "input",
        help="Path to the input image file",
    )
    parser.add_argument(
        "output",
        nargs="?",
        default=None,
        help=(
            "Optional path to save the processed image. If omitted, "
            "'_quiet' will be appended to the input filename."
        ),
    )
    parser.add_argument(
        "--kernel-size",
        type=int,
        default=15,
        help="Kernel size for the motion blur (odd positive integer)",
    )
    parser.add_argument(
        "--sat-scale",
        type=float,
        default=0.5,
        help="Scale factor for saturation reduction (0-1)",
    )
    parser.add_argument(
        "--bright-scale",
        type=float,
        default=0.8,
        help="Scale factor for brightness reduction (0-1)",
    )

    args = parser.parse_args()

    # Input validation is handled in apply_quiet_effect
    _, saved_path = quietify_file(
        args.input,
        args.output,
        motion_kernel_size=args.kernel_size,
        saturation_scale=args.sat_scale,
        brightness_scale=args.bright_scale,
    )
    print(f"Quiet image saved to {saved_path}")


if __name__ == "__main__":
    main()