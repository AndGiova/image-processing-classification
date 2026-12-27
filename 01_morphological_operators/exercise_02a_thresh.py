import cv2
import sys

def main():
    # Expected usage: py exercise_02a_thresh.py input.pgm threshold output.pgm
    if len(sys.argv) != 4:
        print("Expected usage: py exercise_02a_thresh.py <input_image> <threshold> <output_image>")
        sys.exit(1)

    input_file = sys.argv[1]
    try:
        threshold_value = int(sys.argv[2])
    except ValueError:
        print("Error: <threshold> must be an integer.")
        sys.exit(1)

    output_file = sys.argv[3]

    if threshold_value < 0 or threshold_value > 255:
        print("Error: <threshold> must be in [0, 255].")
        sys.exit(1)

    # Load image as grayscale 
    img = cv2.imread(input_file, cv2.IMREAD_GRAYSCALE)
    if img is None:
        print("Error: cannot load input image.")
        sys.exit(1)

    nrows, ncols = img.shape

    # Create output image
    output_img = img.copy()

    # Apply threshold pixel-by-pixel
    for i in range(nrows):
        for j in range(ncols):
            if img[i, j] >= threshold_value:
                output_img[i, j] = 255
            else:
                output_img[i, j] = 0

    # Save result
    cv2.imwrite(output_file, output_img)

if __name__ == "__main__":
    main()
