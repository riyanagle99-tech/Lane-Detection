import cv2
import numpy as np
def HT(img_roi,road_image):
    line_image = road_image.copy()
    lines = cv2.HoughLinesP(
    img_roi,
    rho=1,
    theta=np.pi/180,
    threshold=50,
    minLineLength=40,
    maxLineGap=100
)
    if lines is not None:
        for line in lines:
              x1, y1, x2, y2 = line

              cv2.line(
                line_image,
                (x1, y1),
                (x2, y2),
                (0, 255, 0),
                3
            )

    return line_image

