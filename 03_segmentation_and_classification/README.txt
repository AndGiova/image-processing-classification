Requirements:
- Python 3
- OpenCV for Python (cv2) and NumPy installed

Run Exercise S1a:
py exercise_S1a.py <input_image> <connectivity> <filter_size> <output_image>

Example:
py exercise_S1a.py hitchcock.png 8 1 gradient_c8_n1.png



Run Exercise S1b:
py exercise_S1b.py <input_txt> <input_image> <output_image>

Example:
python exercise_S1b.py input_01.txt immed_gray_inv.pgm output_01.pgm

Input TXT format (input.txt):
  Line 1 - seed column     (int)
  Line 2 - seed row        (int)
  Line 3 - connectivity    (int)   4 or 8
  Line 4 - SE half-size n  (int)   SE width = 2*n+1
  Line 5 - predicate       (str)   seed_diff | mean_diff | range_check
  Line 6 - threshold       (float) similarity threshold

Example input.txt:
  120
  85
  8
  1
  mean_diff
  25.0
