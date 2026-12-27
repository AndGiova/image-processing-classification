# Image Processing & Classification — Mathematical Morphology (UPM)

This repository contains Python implementations of core **Mathematical Morphology**, **Image Segmentation**, and **Image Analysis** algorithms developed for the *Image Processing and Classification* course at the **Universidad Politécnica de Madrid (UPM)**.

All algorithms are implemented in Python using **OpenCV** (`cv2`) and **NumPy** (with `matplotlib` used for visual inspection where specified).

---
1. 01_morphological_operators/ (Exercises 02a–09a)
Implements elementary and composite morphological operations on grayscale and binary PGM images, along with verification scripts for fundamental lattice and filter properties:

Basic Operations & Comparisons: Thresholding (exercise_02a_thresh.py), pixelwise image equality comparison (exercise_02b_compare.py), supremum/maximum (exercise_02c_sup.py), infimum/minimum (exercise_02c_inf.py), and direct vs. separable dilation operation counts (exercise_02d.py).

Elementary Operators: Morphological erosion (exercise_03a_erosion.py) and dilation (exercise_03b_dilation.py).

Morphological Filters: Opening (exercise_04a_opening.py), closing (exercise_04b_closing.py), and alternated filters—closing-opening (exercise_06a_closing_opening.py) and opening-closing (exercise_06b_opening_closing.py).

Property Verification & Analysis: Sequential idempotence checks for opening (05a), closing (05b), closing-opening (07a), and opening-closing (07b), plus visual comparison and additional analysis scripts (exercise_08a.py, exercise_09a.py).

Includes: Test PGM images (cam_74.pgm, cam_74_threshold100.pgm, image1.pgm, image2.pgm, immed_gray_inv.pgm) and a dedicated README.txt with exact CLI commands.

2. 02_flat_zones_and_extrema/ (Exercises 11a–13d & Minima Imposition)
Focuses on connectivity-based region analysis (4- and 8-connected neighborhoods) and regional extrema extraction:

Flat Zones: Single flat-zone extraction from a seed pixel (exercise_11a_flatzone.py) and total flat-zone counting (exercise_12a_fznumber.py).

Regional Extrema: Single regional minimum (exercise_13a_minimum.py) and maximum (exercise_13b_maximum.py) extraction from seed coordinates, as well as full-image minima (exercise_13c_minima.py) and maxima (exercise_13d_maxima.py) detection.

Minima Imposition: Morphological minima imposition using marker images (exercise_min_imp.py), commonly used as a preprocessing step for marker-controlled watershed segmentation.

Includes: Parameter .txt input files, test PGM images (gran01_64.pgm, immed_gray_inv.pgm, immed_gray_inv_20051218_frgr4.pgm, micro24_20060309_grad.pgm, micro24_20060309_markersinsideandfond.pgm), and a dedicated README.txt.

3. 03_segmentation_and_classification/ (Exercises S1a–S1b)
Covers boundary extraction and contextual region-based segmentation techniques:

Morphological Edge Detection (exercise_S1a.py): Extracts edges/gradients using customizable connectivity and structuring element size.

Seeded Region Growing (exercise_S1b.py): Implements iterative region growing from a seed pixel with configurable connectivity (4 or 8), structuring element half-size n (width 2n + 1), similarity predicates (seed_diff, mean_diff, range_check), and threshold.

Includes: Sample parameter file (input_01.txt), test images (hitchcock.png, immed_gray_inv.pgm), and a dedicated README.txt.

👤 Author
Andrea Giovanelli

