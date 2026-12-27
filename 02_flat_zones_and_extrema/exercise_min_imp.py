import sys
import cv2
import numpy as np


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


# Impose binary markers as the only minima of a grayscale image
def im_minima_impose(
    image_in: np.ndarray,
    image_in_markers: np.ndarray,
    return_iterations: bool = False,
) -> np.ndarray | tuple[np.ndarray, int]:
    
    if image_in.ndim != 2 or image_in_markers.ndim != 2:
        raise ValueError("Both inputs must be 2D grayscale images.")

    if image_in.shape != image_in_markers.shape:
        raise ValueError("image_in and image_in_markers must have the same shape.")

    # Ensure uint8 format
    I = image_in.astype(np.uint8)
    M = image_in_markers.astype(np.uint8)

    # Normalize markers to a strict binary image: markers -> 255, background -> 0
    M = np.where(M > 0, 255, 0).astype(np.uint8)

    # Compute Minv: markers become 0, everything else becomes 255
    Minv = np.where(M == 255, 0, 255).astype(np.uint8)

    # Compute I' = I inf Minv (pointwise minimum)
    I_prime = np.minimum(I, Minv).astype(np.uint8)

    # Initialization
    current = Minv.copy()
    iterations = 0

    # Iterative geodesic reconstruction by erosion: Minv_{i+1} = erosion_1(Minv_i) sup I'
    while True:
        eroded = erosion_size1_8conn(current, pad_value=255)
        nxt = np.maximum(eroded, I_prime).astype(np.uint8)

        iterations += 1

        # Stop at idempotence
        if np.array_equal(nxt, current):
            result = nxt
            break

        current = nxt

    if return_iterations:
        return result, iterations
    return result


def main():
    # Expected usage:
    # py exercise_min_imp.py imageI imageInMarkers imageOut
    if len(sys.argv) != 4:
        print("Usage: py exercise_min_imp.py imageI imageInMarkers imageOut")
        sys.exit(1)

    image_in_path = sys.argv[1]
    image_markers_path = sys.argv[2]
    image_out_path = sys.argv[3]

    # Read input images as grayscale
    image_in = cv2.imread(image_in_path, cv2.IMREAD_GRAYSCALE)
    image_in_markers = cv2.imread(image_markers_path, cv2.IMREAD_GRAYSCALE)

    if image_in is None:
        raise ValueError(f"Cannot read input image: {image_in_path}")
    if image_in_markers is None:
        raise ValueError(f"Cannot read marker image: {image_markers_path}")

    # Run the minima imposition algorithm
    image_out, n_iter = im_minima_impose(
        image_in,
        image_in_markers,
        return_iterations=True
    )

    # Save output image
    cv2.imwrite(image_out_path, image_out)

    print(f"Output written to: {image_out_path}")
    print(f"Iterations until idempotence: {n_iter}")


if __name__ == "__main__":
    main()