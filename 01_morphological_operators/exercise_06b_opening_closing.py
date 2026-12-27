import sys
import numpy as np
import cv2

# Reuse the operators implemented in the previous exercises
from exercise_04b_closing import closing_size_i
from exercise_04a_opening import opening_size_i


def opening_closing_size_i(img: np.ndarray, i: int) -> np.ndarray:
    # Opening-closing alternated filter of size i:
    # opening_closing_i(I) = opening_i(closing_i(I))
    if i < 0:
        raise ValueError("i must be non-negative")

    # First apply closing
    closed = closing_size_i(img, i=i)

    # Then apply opening
    out = opening_size_i(closed, i=i)

    return out.astype(np.uint8)


def main() -> None:
    # Expected usage:
    # py exercise_06b_opening_closing.py i input.pgm output.pgm
    if len(sys.argv) != 4:
        print("Usage: py exercise_06b_opening_closing.py i input.pgm output.pgm", file=sys.stderr)
        sys.exit(1)

    i = int(sys.argv[1])
    in_path = sys.argv[2]
    out_path = sys.argv[3]

    # Read input as a grayscale image
    img = cv2.imread(in_path, cv2.IMREAD_GRAYSCALE)
    if img is None:
        raise FileNotFoundError(f"Cannot read input image: {in_path}")

    # Apply opening-closing
    out = opening_closing_size_i(img, i=i)

    # Save result
    cv2.imwrite(out_path, out)


if __name__ == "__main__":
    main()