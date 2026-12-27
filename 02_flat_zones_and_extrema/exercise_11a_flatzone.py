from collections import deque
import sys
import numpy as np
import cv2
import os

# Connectivity masks
MASK_4 = [(-1, 0), (1, 0), (0, -1), (0, 1)]      # 4-connectivity 
MASK_8 = [(-1,-1),(-1,0),(-1,1),
          ( 0,-1),        ( 0,1),
          ( 1,-1),( 1,0),( 1,1)]                 # 8-connectivity 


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
            if (0 <= nr < rows and
                0 <= nc < cols and
                input_image[nr, nc] == seed_value and
                output_image[nr, nc] == 0):

                output_image[nr, nc] = flat_zone_label
                waiting_queue.append((nr, nc))

    return output_image


# Read the input TXT file and return
def parse_input_txt(filename):
    
    with open(filename, "r", encoding="utf-8") as f:
        lines = [line.strip() for line in f.readlines()]

    row = int(lines[0])
    col = int(lines[1])
    connectivity = int(lines[2])
    flat_zone_label = int(lines[3])

    return row, col, connectivity, flat_zone_label


# Main program
# Usage:
# py exercise_11a_flatzone.py input.txt input.pgm output.pgm
def main():
    if len(sys.argv) != 4:
        print("Usage: py exercise_11a_flatzone.py input.txt input.pgm output.pgm")
        sys.exit(1)
    
    txt_path = sys.argv[1]
    input_image_path = sys.argv[2]
    output_image_path = sys.argv[3]

    # Read parameters from the TXT file
    seed_row, seed_col, connectivity, flat_zone_label = parse_input_txt(txt_path)

    # Read the input image in grayscale using OpenCV
    input_image = cv2.imread(input_image_path, cv2.IMREAD_GRAYSCALE)

    # Create the output image
    output_image = np.zeros_like(input_image, dtype=np.uint8)

    # Select the mask
    mask = MASK_8 if connectivity == 8 else MASK_4

    # Run the flat zone extraction
    result = flat_zone_rec(
        output_image=output_image,
        input_image=input_image,
        seed_pixel=(seed_row, seed_col),
        flat_zone_label=flat_zone_label,
        mask=mask
    )

    # Save the result
    cv2.imwrite(output_image_path, result)

    print("Flat zone extraction completed successfully.")
    print(f"Seed pixel      : ({seed_row}, {seed_col})")
    print(f"Connectivity    : {connectivity}")
    print(f"Flat zone label : {flat_zone_label}")
    print(f"Output image    : {output_image_path}")


if __name__ == "__main__":
    main()
