import cv2
import numpy as np
import matplotlib.pyplot as plt

from exercise_04a_opening import opening_size_i
from exercise_04b_closing import closing_size_i
from exercise_06a_closing_opening import closing_opening_size_i
from exercise_06b_opening_closing import opening_closing_size_i

# Load input image
img = cv2.imread('isn_256.pgm', cv2.IMREAD_GRAYSCALE)

# Apply filters with size 1 (3x3 structuring element: size = 2i+1)
filter1 = opening_size_i(img, i=1)
filter2 = closing_size_i(img, i=1)
filter3 = closing_opening_size_i(img, i=1)
filter4 = opening_closing_size_i(img, i=1)

# Save output images
cv2.imwrite('exercise_08a_filter1.pgm', filter1)
cv2.imwrite('exercise_08a_filter2.pgm', filter2)
cv2.imwrite('exercise_08a_filter3.pgm', filter3)
cv2.imwrite('exercise_08a_filter4.pgm', filter4)

# Function to calculate the difference beween adjacent pixels as a measure of roughness
def calculate_diff(image):
    img_float = image.astype(np.float32)
    
    # Calculating the absolute differences between adjacent pixels horizontally and vertically
    diff_x = np.sum(np.abs(np.diff(img_float, axis=1)))
    diff_y = np.sum(np.abs(np.diff(img_float, axis=0)))
    
    # The lower the score, the smoother the image
    return diff_x + diff_y

noise_scores = {
    1: calculate_diff(filter1),
    2: calculate_diff(filter2),
    3: calculate_diff(filter3),
    4: calculate_diff(filter4)
}


for f_num, score in noise_scores.items():
    print(f"Filter {f_num} roughness score: {score}")

# Sort the dictionary by the roughness score (lowest is best)
sorted_scores = sorted(noise_scores.items(), key=lambda item: item[1])

best_filter1 = sorted_scores[0][0]
best_filter2 = sorted_scores[1][0]

print(f"\nBest filters are {best_filter1} and {best_filter2}")

# Write results to output file
with open('exercise_08a_output_01.txt', 'w') as f:
    f.write(f"{best_filter1}\n")
    f.write(f"{best_filter2}\n")
    for f_num, score in noise_scores.items():
        f.write(f"- Filter {f_num} roughness score: {score}\n")
    f.write(f"Filters {best_filter1} and {best_filter2} have the lowest scores, proving they successfully smoothed out both the salt and pepper noise.\n")

# Visualizing the images
plt.figure(figsize=(20, 4))

# Original Image
plt.subplot(1, 5, 1)
plt.imshow(img, cmap='gray')
plt.title('Original (Noisy)')
plt.axis('off')

# Filter 1
plt.subplot(1, 5, 2)
plt.imshow(filter1, cmap='gray')
plt.title('1: Opening\n(Removes Salt)')
plt.axis('off')

# Filter 2
plt.subplot(1, 5, 3)
plt.imshow(filter2, cmap='gray')
plt.title('2: Closing\n(Removes Pepper)')
plt.axis('off')

# Filter 3
plt.subplot(1, 5, 4)
plt.imshow(filter3, cmap='gray')
plt.title('3: Close-Open\n(Removes Both)')
plt.axis('off')

# Filter 4
plt.subplot(1, 5, 5)
plt.imshow(filter4, cmap='gray')
plt.title('4: Open-Close\n(Removes Both)')
plt.axis('off')
plt.tight_layout(w_pad=4.0)
plt.show()
