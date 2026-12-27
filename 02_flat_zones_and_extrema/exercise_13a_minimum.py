from collections import deque
import sys
import cv2
import numpy as np

# Connectivity masks
MASK_4 = [(-1, 0), (1, 0), (0, -1), (0, 1)]
MASK_8 = [
    (-1, -1), (-1, 0), (-1, 1),
    (0, -1),           (0, 1),
    (1, -1),  (1, 0),  (1, 1)
]


def parse_input_txt(filename):
    # Read x (column), y (row), and connectivity from the TXT file
    with open(filename, "r", encoding="utf-8") as f:
        lines = [line.strip() for line in f.readlines() if line.strip()]

    col = int(lines[0])          # x = column
    row = int(lines[1])          # y = row
    connectivity = int(lines[2]) # 4 or 8

    return row, col, connectivity


def is_regional_minimum(input_image, seed_pixel, mask):
    # Get seed position and gray value
    seed_row, seed_col = seed_pixel
    rows, cols = input_image.shape
    seed_value = input_image[seed_row, seed_col]

    # Create the visited image for the flat zone
    visited = np.zeros((rows, cols), dtype=np.uint8)

    # Initialize the queue with the seed pixel
    waiting_queue = deque()
    waiting_queue.append((seed_row, seed_col))
    visited[seed_row, seed_col] = 1

    # Flood-fill the flat zone
    while waiting_queue:
        current_row, current_col = waiting_queue.popleft()

        for dr, dc in mask:
            nr, nc = current_row + dr, current_col + dc

            # Skip neighbors outside the image
            if not (0 <= nr < rows and 0 <= nc < cols):
                continue

            # If the neighbor belongs to the same flat zone and is not visited yet, add it to the queue
            if input_image[nr, nc] == seed_value and visited[nr, nc] == 0:
                visited[nr, nc] = 1
                waiting_queue.append((nr, nc))

    # Check all neighbors of the flat zone
    # A regional minimum must have only neighboring pixels with greater intensity
    for r in range(rows):
        for c in range(cols):
            if visited[r, c] == 1:
                for dr, dc in mask:
                    nr, nc = r + dr, c + dc

                    if not (0 <= nr < rows and 0 <= nc < cols):
                        continue

                    # Consider only pixels outside the flat zone
                    if visited[nr, nc] == 0:
                        if input_image[nr, nc] <= seed_value:
                            return 0

    return 1


def main():
    # Usage:
    # py exercise_13a_minimum.py input.txt input.pgm output.txt
    if len(sys.argv) != 4:
        print("Usage: py exercise_13a_minimum.py input.txt input.pgm output.txt")
        sys.exit(1)

    txt_path = sys.argv[1]
    input_image_path = sys.argv[2]
    output_txt_path = sys.argv[3]

    # Read parameters from the TXT file
    seed_row, seed_col, connectivity = parse_input_txt(txt_path)

    # Read the input image in grayscale
    input_image = cv2.imread(input_image_path, cv2.IMREAD_GRAYSCALE)
    if input_image is None:
        print("Error: cannot read input image.")
        sys.exit(1)

    rows, cols = input_image.shape

    # Check that the seed pixel is inside the image
    if not (0 <= seed_row < rows and 0 <= seed_col < cols):
        print("Error: seed pixel is outside the image.")
        sys.exit(1)

    # Select the connectivity mask
    mask = MASK_8 if connectivity == 8 else MASK_4

    # Compute the result
    result = is_regional_minimum(input_image, (seed_row, seed_col), mask)

    # Write 1 or 0 to the output TXT file
    with open(output_txt_path, "w", encoding="utf-8") as f:
        f.write(str(result))

    print(f"Result written to: {output_txt_path}")
    print(f"Seed pixel: ({seed_col}, {seed_row})")
    print(f"Connectivity: {connectivity}")
    print(f"Regional minimum: {result}")


if __name__ == "__main__":
    main()