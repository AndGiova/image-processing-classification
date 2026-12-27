import cv2
import numpy as np
import sys

OUTPUT_TXT = "exercise_02b_output_01.txt"

def main():
    # Expected usage:
    # py exercise_02b_compare.py image1.pgm image2.pgm
    if len(sys.argv) != 3:
        print("Usage: py exercise_02b_compare.py image1.pgm image2.pgm")
        sys.exit(1)

    path1 = sys.argv[1]
    path2 = sys.argv[2]

    # Load both images as grayscale
    img1 = cv2.imread(path1, cv2.IMREAD_GRAYSCALE)
    img2 = cv2.imread(path2, cv2.IMREAD_GRAYSCALE)

    # Default: not equal
    is_equal = 0 

    # If both images loaded correctly, compare them
    if img1 is not None and img2 is not None:
        # 1) Check size
        if img1.shape == img2.shape:
            # 2) Check all pixel values
            if np.array_equal(img1, img2):
                is_equal = 1

    # Write result to the required output file
    with open(OUTPUT_TXT, "w") as f:
        f.write(str(is_equal))

if __name__ == "__main__":
    main()
