
import cv2
import numpy as np

def roi(image):
    height, width = image.shape

    mask = np.zeros_like(image)

    points = np.array([
        (int(width * 0.02), int(height * 0.95)),
        (int(width * 0.46), int(height * 0.46)),
        (int(width * 0.54), int(height * 0.46)),
        (int(width * 0.98), int(height * 0.95))
    ], dtype=np.int32)

    cv2.fillPoly(mask, [points], 255)

    Masked_edges = cv2.bitwise_and(image, image, mask=mask)

    return Masked_edges
