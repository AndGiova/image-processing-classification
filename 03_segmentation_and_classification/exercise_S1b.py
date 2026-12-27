from collections import deque
import sys
import numpy as np
import cv2



# Build neighbour mask from connectivity and SE size n

def build_mask(connectivity, n):
    offsets = []

    if connectivity == 4:
        # Cross shape: n steps along each of the 4 cardinal axes
        for step in range(1, n + 1):
            for dr, dc in [(-step, 0), (step, 0), (0, -step), (0, step)]:
                offsets.append((dr, dc))
    else:
        # Full square: every cell in the (2n+1)x(2n+1) window except centre
        for dr in range(-n, n + 1):
            for dc in range(-n, n + 1):
                if dr != 0 or dc != 0:
                    offsets.append((dr, dc))

    return offsets



# Similarity predicates (factory functions)
# Each factory returns a callable: predicate(img, row, col, stats) -> bool
# 'stats' is a dict {'sum', 'count', 'min', 'max'} updated after each accepted pixel

# Accepts a pixel if |I(p) - I(seed)| < threshold
def make_seed_diff_predicate(threshold):
    seed_val = [None]   # list used as mutable closure container

    def predicate(img, row, col, stats):
        pixel_val = float(img[row, col])
        if seed_val[0] is None:          # first call: capture the seed value
            seed_val[0] = pixel_val
        return abs(pixel_val - seed_val[0]) < threshold

    return predicate


#  Accepts a pixel if |I(p) - mean(region)| < threshold
def make_mean_diff_predicate(threshold):
    def predicate(img, row, col, stats):
        if stats['count'] == 0:          # empty region: always accept the seed
            return True
        mean_val = stats['sum'] / stats['count']
        return abs(float(img[row, col]) - mean_val) < threshold

    return predicate

# Accepts a pixel if I(p) is within [min(region)-T, max(region)+T]
def make_range_check_predicate(threshold):
    def predicate(img, row, col, stats):
        if stats['count'] == 0:          # empty region: always accept the seed
            return True
        val = float(img[row, col])
        return (stats['min'] - threshold) <= val <= (stats['max'] + threshold)

    return predicate


# Map predicate name (from input.txt) -> factory function
PREDICATE_FACTORIES = {
    'seed_diff':   make_seed_diff_predicate,
    'mean_diff':   make_mean_diff_predicate,
    'range_check': make_range_check_predicate,
}


# Core region growing algorithm

def region_growing(input_image, output_image, seed_pixel, region_label, mask, predicate):
    rows, cols = input_image.shape
    seed_row, seed_col = seed_pixel

    # Running statistics used by global predicates (mean_diff, range_check)
    stats = {'sum': 0.0, 'count': 0, 'min': float('inf'), 'max': float('-inf')}

    waiting_queue = deque()

    # Label the seed pixel and push it into the queue
    output_image[seed_row, seed_col] = region_label
    waiting_queue.append((seed_row, seed_col))

    # Update stats with the seed pixel value
    seed_val = float(input_image[seed_row, seed_col])
    stats['sum']   += seed_val
    stats['count'] += 1
    stats['min']    = seed_val
    stats['max']    = seed_val

    # Expand the region using FIFO order (breadth-first)
    while waiting_queue:
        current_row, current_col = waiting_queue.popleft()

        # Visit all neighbours defined by the mask
        for dr, dc in mask:
            nr, nc = current_row + dr, current_col + dc

            # Skip out-of-bounds or already-labelled pixels
            if not (0 <= nr < rows and 0 <= nc < cols):
                continue
            if output_image[nr, nc] != 0:
                continue

            # Evaluate the similarity predicate
            if predicate(input_image, nr, nc, stats):

                # Accept the pixel: label it and add it to the queue
                output_image[nr, nc] = region_label
                waiting_queue.append((nr, nc))

                # Update running statistics for global predicates
                val = float(input_image[nr, nc])
                stats['sum']   += val
                stats['count'] += 1
                stats['min']    = min(stats['min'], val)
                stats['max']    = max(stats['max'], val)

    return output_image


# Input file parser  
def parse_input_txt(filename):
    with open(filename, "r", encoding="utf-8") as f:
        lines = [line.strip() for line in f.readlines()]

    seed_col     = int(lines[0])
    seed_row     = int(lines[1])
    connectivity = int(lines[2])
    n            = int(lines[3])
    predicate    = lines[4]
    threshold    = float(lines[5])

    return seed_col, seed_row, connectivity, n, predicate, threshold


# Main program
def main():
    if len(sys.argv) != 4:
        print("Usage: python exercise_S1b.py input.txt input.pgm output.pgm")
        sys.exit(1)

    txt_path          = sys.argv[1]
    input_image_path  = sys.argv[2]
    output_image_path = sys.argv[3]

    # Read parameters from the TXT file
    seed_col, seed_row, connectivity, n, pred_name, threshold = \
        parse_input_txt(txt_path)

    # Validate connectivity
    if connectivity not in (4, 8):
        print("Error: connectivity must be 4 or 8")
        sys.exit(1)

    # Validate predicate name
    if pred_name not in PREDICATE_FACTORIES:
        print(f"Error: predicate must be one of {list(PREDICATE_FACTORIES)}")
        sys.exit(1)

    # Read the input image in grayscale
    input_image = cv2.imread(input_image_path, cv2.IMREAD_GRAYSCALE)
    if input_image is None:
        print(f"Error: could not load image '{input_image_path}'")
        sys.exit(1)

    # Create the output image (all zeros = unassigned background)
    output_image = np.zeros_like(input_image, dtype=np.uint8)

    # Build the neighbour mask from connectivity and SE size n
    mask = build_mask(connectivity, n)

    # Instantiate the chosen similarity predicate with the given threshold
    predicate = PREDICATE_FACTORIES[pred_name](threshold)

    # Run the region growing algorithm
    result = region_growing(
        input_image  = input_image,
        output_image = output_image,
        seed_pixel   = (seed_row, seed_col),
        region_label = 255,
        mask         = mask,
        predicate    = predicate
    )

    # Save the result
    cv2.imwrite(output_image_path, result)

    print("Region growing completed successfully.")
    print(f"  Seed pixel   : col={seed_col}, row={seed_row}")
    print(f"  Connectivity : {connectivity}")
    print(f"  SE size      : {2*n+1}x{2*n+1}  (n={n})")
    print(f"  Predicate    : {pred_name}  (threshold={threshold})")
    print(f"  Output image : {output_image_path}")


if __name__ == "__main__":
    main()