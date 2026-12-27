import sys
import cv2
import numpy as np

# structuring element with connectivity and size as parameters
def build_structuring_element(connectivity: int, n: int) -> np.ndarray:

    if connectivity not in (4, 8):
        raise ValueError("connectivity must be 4 or 8")

    if n < 0:
        raise ValueError("n must be >= 0")

    ksize = 2 * n + 1

    if connectivity == 4:
        # Cross-shaped kernel for 4-connectivity
        kernel = cv2.getStructuringElement(cv2.MORPH_CROSS, (ksize, ksize))
    else:
        # Square kernel for 8-connectivity
        kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (ksize, ksize))

    return kernel

# gradient(I) = dilation(I) - erosion(I) image, connectivity and size as parameters
def morphological_gradient(image: np.ndarray, connectivity: int, n: int) -> np.ndarray:
    
    kernel = build_structuring_element(connectivity, n)

    # Apply dilation and erosion with the selected structuring element
    dilated = cv2.dilate(image, kernel)
    eroded = cv2.erode(image, kernel)

    # Subtract erosion from dilation to obtain the contour image
    gradient = cv2.subtract(dilated, eroded)

    return gradient


def main():
    # Check the number of command-line arguments
    if len(sys.argv) != 5:
        print("Usage: py exercise_S1a.py <input_image> <connectivity: 4|8> <filter_size> <output_image>")
        sys.exit(1)

    input_path = sys.argv[1]
    connectivity = int(sys.argv[2])
    n = int(sys.argv[3])
    output_path = sys.argv[4]

    # Load the input image in grayscale
    image = cv2.imread(input_path, cv2.IMREAD_GRAYSCALE)

    if image is None:
        print(f"Error: cannot open image '{input_path}'")
        sys.exit(1)

    # Compute the morphological gradient
    gradient = morphological_gradient(image, connectivity, n)

    # Save the result image
    cv2.imwrite(output_path, gradient)

    # Show input and output images
    cv2.imshow("Input image", image)
    cv2.imshow("Morphological gradient", gradient)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    print(f"Output saved as: {output_path}")


if __name__ == "__main__":
    main()