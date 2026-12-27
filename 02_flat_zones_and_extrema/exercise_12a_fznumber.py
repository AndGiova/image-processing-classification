from collections import deque
import sys
import os
import numpy as np
import cv2

# Connectivity masks
MASK_4 = [(-1, 0), (1, 0), (0, -1), (0, 1)]
MASK_8 = [
    (-1, -1), (-1, 0), (-1, 1),
    (0, -1),           (0, 1),
    (1, -1),  (1, 0),  (1, 1)
]

# Grow the flat zone of the seed pixel and assign the same label to all connected pixels with the same gray level
def flat_zone_rec(output_image, input_image, seed_pixel, flat_zone_label, mask):
    
    seed_row, seed_col = seed_pixel
    rows, cols = input_image.shape
    seed_value = input_image[seed_row, seed_col]

    waiting_queue = deque()

    # Label the seed pixel and push it into the queue
    output_image[seed_row, seed_col] = flat_zone_label
    waiting_queue.append((seed_row, seed_col))

    # Expand the flat zone using FIFO order
    while waiting_queue:
        current_row, current_col = waiting_queue.popleft()

        # Visit all neighbors defined by the mask
        for dr, dc in mask:
            nr, nc = current_row + dr, current_col + dc

            # Add the neighbor if it is inside the image, has the same value as the seed, and is still unlabeled
            if (
                0 <= nr < rows and
                0 <= nc < cols and
                input_image[nr, nc] == seed_value and
                output_image[nr, nc] == 0):
                
                output_image[nr, nc] = flat_zone_label
                waiting_queue.append((nr, nc))

    return output_image


# Read connectivity from the TXT file
def parse_input_txt(filename):

    with open(filename, "r", encoding="utf-8") as f:
        lines = [line.strip() for line in f.readlines()]

    connectivity = int(lines[0])

    if connectivity not in (4, 8):
        raise ValueError("Connectivity must be 4 or 8.")

    return connectivity

# Scan the whole image from top-left to bottom-right: every time an unlabeled pixel is found, start a new flat zone
# start a new flat zone using the previously implemented recursive region-growing logic
def label_all_flat_zones(input_image, connectivity):

    rows, cols = input_image.shape
    output_labels = np.zeros((rows, cols), dtype=np.uint32)

    mask = MASK_8 if connectivity == 8 else MASK_4
    current_label = 0

    for r in range(rows):
        for c in range(cols):
            if output_labels[r, c] == 0:
                current_label += 1
                flat_zone_rec(
                    output_image=output_labels,
                    input_image=input_image,
                    seed_pixel=(r, c),
                    flat_zone_label=current_label,
                    mask=mask
                )

    return current_label


# Write the total number of flat zones on a single line
def write_output_txt(output_txt_path, total_flat_zones):
    
    with open(output_txt_path, "w", encoding="utf-8") as f:
        f.write(f"{total_flat_zones}\n")


def main():
    # Usage:
    # py exercise_12a_fznumber.py input.txt input.pgm output.txt
    if len(sys.argv) != 4:
        print("Usage: py exercise_12a_fznumber.py input.txt input.pgm output.txt")
        sys.exit(1)

    txt_path = sys.argv[1]
    input_image_path = sys.argv[2]
    output_txt_path = sys.argv[3]

    connectivity = parse_input_txt(txt_path)

    input_image = cv2.imread(input_image_path, cv2.IMREAD_GRAYSCALE)
    if input_image is None:
        print(f"Error: unable to read input image: {input_image_path}")
        sys.exit(1)

    total_flat_zones = label_all_flat_zones(input_image, connectivity)

    write_output_txt(output_txt_path, total_flat_zones)

    print("Flat-zone labeling completed successfully.")
    print(f"Connectivity      : {connectivity}")
    print(f"Total flat zones  : {total_flat_zones}")
    print(f"Output text file  : {output_txt_path}")



if __name__ == "__main__":
    main()