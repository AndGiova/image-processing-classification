Requirements:
- Python 3
- OpenCV for Python (cv2) and NumPy installed

Run Exercise 02a (threshold):
py exercise_02a_thresh.py <input_image.pgm> <threshold_value> <output_image.pgm>
Example:
py exercise_02a_thresh.py cam_74.pgm 100 exercise_02a_output_01.pgm

Run Exercise 02b (compare two PGM images):
py exercise_02b_compare.py <image1.pgm> <image2.pgm>
Output is written to: exercise_02b_output_01.txt (1 if equal, 0 otherwise)
Examples:
py exercise_02b_compare.py cam_74.pgm cam_74_threshold100.pgm
py exercise_02b_compare.py exercise_02a_output_01.pgm cam_74_threshold100.pgm

Run Exercise 02c (sup - pixelwise maximum of two PGM images):
py exercise_02c_sup.py <image1.pgm> <image2.pgm> <output_image.pgm>
Example:
py exercise_02c_sup.py image1.pgm image2.pgm exercise_02c_output_01.pgm

Run Exercise 02c (inf - pixelwise minimum of two PGM images):
py exercise_02c_inf.py <image1.pgm> <image2.pgm> <output_image.pgm>
Example:
py exercise_02c_inf.py image1.pgm image2.pgm exercise_02c_output_02.pgm

Run Exercise 02d (dilation: direct vs separable + operation count):
py exercise_02d.py

Run Exercise 03a (morphological erosion):
py exercise_03a_erosion.py <i> <input_image.pgm> <output_image.pgm>
Example:
py exercise_03a_erosion.py 1 immed_gray_inv.pgm exercise_03a_ero.pgm

Run Exercise 03b (morphological dilation):
py exercise_03b_dilation.py <i> <input_image.pgm> <output_image.pgm>
Example:
py exercise_03b_dilation.py 2 immed_gray_inv.pgm exercise_03b_dil.pgm

Exercices 04a/04b:
Notes: these scripts reuse and import functions from Exercise 03a (erosion) and Exercise 03b (dilation).
Run the scripts from the same folder where exercise_03a_erosion.py, exercise_03b_dilation.py, exercise_04a_opening.py, and exercise_04b_closing.py are located, so the imports work correctly.

Run Exercise 04a (morphological opening):
py exercise_04a_opening.py <i> <input_image.pgm> <output_image.pgm>
Example:
py exercise_04a_opening.py 1 immed_gray_inv.pgm exercise_04a_ope.pgm

Run Exercise 04b (morphological closing):
py exercise_04b_closing.py <i> <input_image.pgm> <output_image.pgm>
Example:
py exercise_04b_closing.py 1 immed_gray_inv.pgm exercise_04b_clo.pgm

Run Exercise 05a (idempotence of opening):
It verifies that applying opening twice with the same size i does not change the result:
opening_i(opening_i(I)) = opening_i(I). The two output images should be identical.

Example (with cam_74.pgm and i=5):
py exercise_04a_opening.py 5 cam_74.pgm exercise_04a_output_01.pgm
py exercise_04a_opening.py 5 exercise_04a_output_01.pgm exercise_04a_output_02.pgm
py exercise_02b_compare.py exercise_04a_output_01.pgm exercise_04a_output_02.pgm

Result:
The script exercise_02b_compare.py writes "exercise_02b_output_01.txt":
- 1 means the two images are identical (idempotence verified)
- 0 means the two images differ

Run Exercise 05b (idempotence of closing):
It verifies that applying closing twice with the same size i does not change the result:
closing_i(closing_i(I)) = closing_i(I). The two output images should be identical.

Commands (example with cam_74.pgm and i=5):
py exercise_04b_closing.py 5 cam_74.pgm exercise_04b_output_01.pgm
py exercise_04b_closing.py 5 exercise_04b_output_01.pgm exercise_04b_output_02.pgm
py exercise_02b_compare.py exercise_04b_output_01.pgm exercise_04b_output_02.pgm

Result:
Check the file "exercise_02b_output_01.txt" (1 if equal, 0 otherwise)

Exercises 06a/06b:
Notes: these scripts reuse and import functions from Exercise 04a (opening) and Exercise 04b (closing).
Run the scripts from the same folder where exercise_04a_opening.py, exercise_04b_closing.py, exercise_03a_erosion.py, and exercise_03b_dilation.py are located, so imports work correctly.

Run Exercise 06a (closing_opening):
py exercise_06a_closing_opening.py <i> <input_image.pgm> <output_image.pgm>

Example:
py exercise_06a_closing_opening.py 2 immed_gray_inv.pgm exercise_06a_output_01.pgm

Run Exercise 06b (opening_closing):
py exercise_06b_opening_closing.py <i> <input_image.pgm> <output_image.pgm>

Example:
py exercise_06b_opening_closing.py 2 immed_gray_inv.pgm exercise_06b_output_01.pgm

Exercise 07a (idempotence of closing-opening alternated filter)
It verifies that applying the closing-opening alternated filter twice with the same size i does not change the result:
closing_opening_i(closing_opening_i(I)) = closing_opening_i(I). The two output images should be identical.

Example (with cam_74.pgm and i=5):
py exercise_06a_closing_opening.py 5 cam_74.pgm exercise_07a_output_01.pgm
py exercise_06a_closing_opening.py 5 exercise_07a_output_01.pgm exercise_07a_output_02.pgm
py exercise_02b_compare.py exercise_07a_output_01.pgm exercise_07a_output_02.pgm

Result:
The script exercise_02b_compare.py writes "exercise_02b_output_01.txt":
- 1 means the two images are identical (idempotence verified)
- 0 means the two images differ

Exercise 07b (idempotence of opening-closing alternated filter)
It verifies that applying the opening-closing alternated filter twice with the same size i does not change the result:
opening_closing_i(opening_closing_i(I)) = opening_closing_i(I).The two output images should be identical.

Example (with cam_74.pgm and i=5):
py exercise_06b_opening_closing.py 5 cam_74.pgm exercise_07b_output_01.pgm
py exercise_06b_opening_closing.py 5 exercise_07b_output_01.pgm exercise_07b_output_02.pgm
py exercise_02b_compare.py exercise_07b_output_01.pgm exercise_07b_output_02.pgm

Result:
Check the file "exercise_02b_output_01.txt" (1 if equal, 0 otherwise)

Run Exercise 08a:
py exercise_08a.py

Notes:
- The script shows a visual result using matplotlib (plt.show()) so you need matplotlib installed to see the images.
- The script also imports functions from previous exercises (exercise_04a_opening, exercise_04b_closing, exercise_06a_closing_opening, exercise_06b_opening_closing), so run it from the same folder where those files are present to make imports work.

Run Exercise 09a:
py exercise_09a.py i input.pgm

Example:
py exercise_09a.py 2 cam_74.pgm

Notes:
- This script imports closing_opening_size_i from exercise_06a_closing_opening.py, so run it from the same folder where that file is located.
- It also runs exercise_02b_compare.py to compare the two outputs; that script must be available in the same folder as well.

