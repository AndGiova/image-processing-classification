Requirements:
- Python 3
- OpenCV for Python (cv2)
- NumPy

Run Exercise 11a:
py exercise_11a_flatzone.py input.txt input.pgm output.pgm

Example:
py exercise_11a_flatzone.py exercise_11a_input_02.txt gran01_64.pgm exercise_11a_output_02.pgm

Input file format (input.txt):
The input text file must contain 4 lines:

1. x coordinate of the pixel (column)
2. y coordinate of the pixel (row)
3. connectivity value: 4 or 8
4. flat zone label: gray value assigned to the extracted flat zone in the output image

Example input.txt:
36
57
8
255


Run Exercise 12a:
py exercise_12a_fznumber.py input.txt input.pgm output.txt

Example: 
py exercise_12a_fznumber.py exercise_12a_input_01.txt immed_gray_inv.pgm  exercise_12a_output_02.txt

Input file format for Exercise 12a (input.txt):
The input text file must contain 1 line:

1. connectivity value: 4 or 8

Example input.txt for Exercise 12a:
8

Output file format for Exercise 12a (output.txt):
The output text file must contain 1 line with the number of flat zones
(an integer number).


Run Exercise 13a:
py exercise_13a_minimum.py input.txt input.pgm output.txt

Example:
py exercise_13a_minimum.py exercise_13a_input_02.txt immed_gray_inv_20051218_frgr4.pgm exercise_13a_output_02.txt

Input file format (input.txt):
The input text file must contain 3 lines:

1. x coordinate of the pixel (column)
2. y coordinate of the pixel (row)
3. connectivity value: 4 or 8

Example input.txt:
60
35
8


Run Exercise 13b:
py exercise_13b_maximum.py input.txt input.pgm output.txt

Example:
py exercise_13b_maximum.py exercise_13b_input_02.txt immed_gray_inv_20051218_frgr4.pgm exercise_13b_output_02.txt

Input file format (input.txt):
The input text file must contain 3 lines:

1. x coordinate of the pixel (column)
2. y coordinate of the pixel (row)
3. connectivity value: 4 or 8

Example input.txt:
20
15
8


Run Exercise 13c:
py exercise_13c_minima.py input.pgm output.pgm

Example:
py exercise_13c_minima.py immed_gray_inv_20051218_frgr4.pgm exercise_13c_output_01.pgm


Example Exercise 13d:
py exercise_13d_maxima.py input.pgm output.pgm

Example:
py exercise_13d_maxima.py immed_gray_inv_20051218_frgr4.pgm exercise_13d_output_01.pgm


Exercise Minima Imposition:
py exercise_min_imp.py imageI imageInMarkers imageOut

Example:
py exercise_min_imp.py micro24_20060309_grad.pgm micro24_20060309_markersinsideandfond.pgm exercise_min_imp_output_01.pgm
