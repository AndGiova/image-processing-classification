import sys
import numpy as np
import cv2

# Reuse the functions implemented in the previous exercise
from exercise_03a_erosion import erosion_size_i
from exercise_03b_dilation import dilation_size_i


def closing_size_i(img: np.ndarray, i: int) -> np.ndarray:
    # Grayscale morphological closing of size i:
    # closing_i(I) = erosion_i( dilation_i(I) )
    if i < 0:
        raise ValueError("i must be non-negative")

    # First dilate 
    dilated = dilation_size_i(img, i=i, pad_value=0)

    # Then erode 
    closed = erosion_size_i(dilated, i=i, pad_value=255)

    return closed.astype(np.uint8)


def main():
    # Expected usage:
    # py exercise_04b_closing.py i input.pgm output.pgm
    if len(sys.argv) != 4:
        print("Usage: py exercise_04b_closing.py i input.pgm output.pgm", file=sys.stderr)
        sys.exit(1)

    i = int(sys.argv[1])
    in_path = sys.argv[2]
    out_path = sys.argv[3]

    # Read input as a grayscale image
    img = cv2.imread(in_path, cv2.IMREAD_GRAYSCALE)
    if img is None:
        raise FileNotFoundError(f"Cannot read input image: {in_path}")

    # Apply closing
    out = closing_size_i(img, i=i)

    # Save result
    cv2.imwrite(out_path, out)


if __name__ == "__main__":
    main()
