import sys
import numpy as np
import cv2

def erosion_size1_8conn(img: np.ndarray, pad_value: int = 255) -> np.ndarray:
    # Grayscale erosion with a 3x3 square (8-connectivity neighborhood):
    # implemented as a 3x3 min-filter with constant padding
    if img.ndim != 2:
        raise ValueError("Expected a grayscale image")
    if img.dtype != np.uint8:
        img = img.astype(np.uint8)

    h, w = img.shape
    padded = np.pad(img, ((1, 1), (1, 1)), mode="constant", constant_values=pad_value)

    # Min over the 9 shifted views (3x3 neighborhood)
    views = [
        padded[0:h,   0:w],   padded[0:h,   1:w+1], padded[0:h,   2:w+2],
        padded[1:h+1, 0:w],   padded[1:h+1, 1:w+1], padded[1:h+1, 2:w+2],
        padded[2:h+2, 0:w],   padded[2:h+2, 1:w+1], padded[2:h+2, 2:w+2],
    ]
    out = views[0].copy()
    for v in views[1:]:
        out = np.minimum(out, v)
    return out.astype(np.uint8)

def erosion_size_i(img: np.ndarray, i: int, pad_value: int = 255) -> np.ndarray:
    # Compute erosion of size i using repeated elementary erosions of size 1:
    # e_i(I) = e_1 applied i times
    if i < 0:
        raise ValueError("i must be non-negative")
    out = img
    for _ in range(i):
        out = erosion_size1_8conn(out, pad_value=pad_value)
    return out

def main():
    # Expected usage:
    # py exercise_03a_erosion i input.pgm output.pgm
    if len(sys.argv) != 4:
        print("Usage: py exercise_03a_erosion.py i input.pgm output.pgm", file=sys.stderr)
        sys.exit(1)

    i = int(sys.argv[1])
    in_path = sys.argv[2]
    out_path = sys.argv[3]

    img = cv2.imread(in_path, cv2.IMREAD_GRAYSCALE)
    if img is None:
        raise FileNotFoundError(f"Cannot read input image: {in_path}")

    out = erosion_size_i(img, i=i, pad_value=255)
    
    cv2.imwrite(out_path, out)

if __name__ == "__main__":
    main()