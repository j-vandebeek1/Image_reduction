import cv2
import numpy as np

orig = cv2.imread("dataset/original/test_image.jpg")
png = cv2.imread("dataset/source_png/test_image.png")

if orig is None or png is None:
    print("Could not load images")
else:
    diff = np.abs(orig.astype(int) - png.astype(int))
    print("Max pixel difference:", diff.max())
