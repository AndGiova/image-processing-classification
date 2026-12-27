import sys
import numpy as np
import cv2


def dilation_size1_8conn(img: np.ndarray, pad_value: int = 0) -> np.ndarray:
    # Grayscale dilation with a 3x3 square (8-connectivity neighborhood):
    # implemented as a 3x3 max-filter with constant padding
    if img.ndim != 2:
        raise ValueError("Expected a grayscale image")
    if img.dtype != np.uint8:
        img = img.astype(np.uint8)

    h, w = img.shape
    padded = np.pad(img, ((1, 1), (1, 1)), mode="constant", constant_values=pad_value)

    # Max over the 9 shifted views (3x3 neighborhood)
    views = [
        padded[0:h,   0:w],   padded[0:h,   1:w+1], padded[0:h,   2:w+2],
        padded[1:h+1, 0:w],   padded[1:h+1, 1:w+1], padded[1:h+1, 2:w+2],
        padded[2:h+2, 0:w],   padded[2:h+2, 1:w+1], padded[2:h+2, 2:w+2],
    ]
    out = views[0].copy()
    for v in views[1:]:
        out = np.maximum(out, v)
    return out.astype(np.uint8)


def dilation_size_i(img: np.ndarray, i: int, pad_value: int = 0) -> np.ndarray:
    # Compute dilation of size i using repeated elementary dilations of size 1:
    # d_i(I) = d_1 applied i times
    if i < 0:
        raise ValueError("i must be non-negative")
    out = img
    for _ in range(i):
        out = dilation_size1_8conn(out, pad_value=pad_value)
    return out


def main():
    # Expected usage:
    # py exercise_03b_dilation.py i input.pgm output.pgm
    if len(sys.argv) != 4:
        print("Usage: py exercise_03b_dilation.py i input.pgm output.pgm", file=sys.stderr)
        sys.exit(1)

    i = int(sys.argv[1])
    in_path = sys.argv[2]
    out_path = sys.argv[3]

    img = cv2.imread(in_path, cv2.IMREAD_GRAYSCALE)
    if img is None:
        raise FileNotFoundError(f"Cannot read input image: {in_path}")

    out = dilation_size_i(img, i=i, pad_value=0)

    cv2.imwrite(out_path, out)


if __name__ == "__main__":
    main()