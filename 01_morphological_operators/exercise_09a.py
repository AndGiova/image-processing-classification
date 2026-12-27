import sys
import cv2
import numpy as np

from exercise_06a_closing_opening import closing_opening_size_i

def main():
    # Expected usage:
    # py exercise_09a.py i input.pgm
    if len(sys.argv) != 3:
        print("Usage: py exercise_09a.py i input.pgm", file=sys.stderr)
        sys.exit(1)

    i = int(sys.argv[1])
    in_path = sys.argv[2]

    img = cv2.imread(in_path, cv2.IMREAD_GRAYSCALE)
    if img is None:
        raise FileNotFoundError(f"Cannot read input image: {in_path}")
    # apply filter twice
    result1 = closing_opening_size_i(img, i)
    result2 = closing_opening_size_i(result1, i)

    # save intermediate results for inspection
    exercise_09a_result = "exercise_09a_result"
    path1 = f"{exercise_09a_result}_1.pgm"
    path2 = f"{exercise_09a_result}_2.pgm"
    cv2.imwrite(path1, result1)
    cv2.imwrite(path2, result2)

    # use exercise_02b_compare to check equality
    import subprocess
    subprocess.run([sys.executable, "exercise_02b_compare.py", path1, path2], check=True)
    # read the comparison output file produced by 02b
    with open("exercise_02b_output_01.txt") as f:
        equal_flag = f.read().strip()

    if equal_flag == "1":
        print("closing-opening filter is idempotent (second application changes nothing).")
    else:
        print("closing-opening filter is NOT idempotent on this image.")

if __name__ == "__main__":
    main()
