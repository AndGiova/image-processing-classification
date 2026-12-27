import sys
import cv2
import numpy as np

def main():
    # Expected usage: 
    # py exercise_02c_sup.py input1.pgm input2.pgm output.pgm
    if len(sys.argv) != 4:
        print("Usage: py exercise_02c_sup.py input1.pgm input2.pgm output.pgm")
        sys.exit(1)

    in1, in2, out = sys.argv[1], sys.argv[2], sys.argv[3]

    # Read the two input images
    I1 = cv2.imread(in1, cv2.IMREAD_GRAYSCALE)
    I2 = cv2.imread(in2, cv2.IMREAD_GRAYSCALE)

    # If imread fails, it returns None
    if I1 is None or I2 is None:
        raise ValueError("Error: could not read one of the input PGM files")

    # The sup requires same image size
    if I1.shape != I2.shape:
        raise ValueError("Error: input images must have the same width and height")

    # Supremum (sup) for grayscale images = pointwise maximum:
    # out(x,y) = max(I1(x,y), I2(x,y))
    Isup = np.maximum(I1, I2)

    # Write the output image to disk
    cv2.imwrite(out, Isup)

if __name__ == "__main__":
    main()
