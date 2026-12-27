from collections import deque
import sys
import cv2
import numpy as np

# 8-connectivity mask
MASK_8 = [
    (-1, -1), (-1, 0), (-1, 1),
    (0, -1),           (0, 1),
    (1, -1),  (1, 0),  (1, 1)
]


def flood_flat_zone(input_image, start_row, start_col, visited):
    # Extract the whole flat zone connected to the starting pixel
    rows, cols = input_image.shape
    gray_value = input_image[start_row, start_col]

    queue = deque()
    queue.append((start_row, start_col))
    visited[start_row, start_col] = 1

    flat_zone = []

    while queue:
        r, c = queue.popleft()
        flat_zone.append((r, c))

        for dr, dc in MASK_8:
            nr, nc = r + dr, c + dc

            # Skip pixels outside the image
            if not (0 <= nr < rows and 0 <= nc < cols):
                continue

            # Add only pixels with the same gray value
            if visited[nr, nc] == 0 and input_image[nr, nc] == gray_value:
                visited[nr, nc] = 1
                queue.append((nr, nc))

    return flat_zone, gray_value


def is_regional_minimum(input_image, flat_zone, gray_value):
    # A flat zone is a regional minimum if all neighboring pixels outside the flat zone have strictly greater gray value
    rows, cols = input_image.shape
    flat_zone_set = set(flat_zone)

    for r, c in flat_zone:
        for dr, dc in MASK_8:
            nr, nc = r + dr, c + dc

            # Skip pixels outside the image
            if not (0 <= nr < rows and 0 <= nc < cols):
                continue

            # Consider only neighbors outside the flat zone
            if (nr, nc) not in flat_zone_set:
                if input_image[nr, nc] <= gray_value:
                    return False

    return True


def compute_regional_minima(input_image):
    # Create the binary output image: 255 for regional minima, 0 elsewhere
    rows, cols = input_image.shape
    visited = np.zeros((rows, cols), dtype=np.uint8)
    output_image = np.zeros((rows, cols), dtype=np.uint8)

    for r in range(rows):
        for c in range(cols):
            if visited[r, c] == 0:
                flat_zone, gray_value = flood_flat_zone(input_image, r, c, visited)

                if is_regional_minimum(input_image, flat_zone, gray_value):
                    for rr, cc in flat_zone:
                        output_image[rr, cc] = 255

    return output_image


def main():
    # Usage:
    # py exercise_13c_minima.py input.pgm output.pgm
    if len(sys.argv) != 3:
        print("Usage: py exercise_13c_minima.py input.pgm output.pgm")
        sys.exit(1)

    input_image_path = sys.argv[1]
    output_image_path = sys.argv[2]

    # Read the input image in grayscale
    input_image = cv2.imread(input_image_path, cv2.IMREAD_GRAYSCALE)
    if input_image is None:
        print("Error: cannot read input image.")
        sys.exit(1)

    # Compute regional minima
    output_image = compute_regional_minima(input_image)

    # Save the output image
    cv2.imwrite(output_image_path, output_image)

    print(f"Result written to: {output_image_path}")


if __name__ == "__main__":
    main()