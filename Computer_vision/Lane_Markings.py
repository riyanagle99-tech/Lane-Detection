
import cv2
import numpy as np


def Lane(img_roi, road_image):

    line_image = road_image.copy()

    left_points = []
    right_points = []

    # Hough Line Transform
    lines = cv2.HoughLinesP(
        img_roi,
        1,
        np.pi / 180,
        threshold=50,
        minLineLength=40,
        maxLineGap=100
    )

    if lines is not None:

        print("Hough output shape:", lines.shape)

        for line in lines:

            # Extract coordinates
            x1, y1, x2, y2 = line

            # Skip vertical lines
            if x2 == x1:
                continue

            # Calculate slope
            slope = (y2 - y1) / (x2 - x1)

            print("Slope:", slope)

            # Left lane candidates
            if -2 < slope < -0.5:

                left_points.append((x1, y1))
                left_points.append((x2, y2))

            # Right lane candidates
            elif 0.5 < slope < 2:

                right_points.append((x1, y1))
                right_points.append((x2, y2))

    else:
        print("No Hough lines detected!")

    # Debugging: count candidate points
    print("Left points:", len(left_points))
    print("Right points:", len(right_points))

    height, width = road_image.shape[:2]

    y_bottom = int(height * 0.95)
    y_top = int(height * 0.46)

    # LEFT LANE FITTING
    if len(left_points) >= 2:

        x_points = [point[0] for point in left_points]
        y_points = [point[1] for point in left_points]

        m, b = np.polyfit(x_points, y_points, 1)

        print("Left fitted slope:", m)

        if abs(m) > 1e-6:

            x_bottom = int((y_bottom - b) / m)
            x_top = int((y_top - b) / m)

            cv2.line(
                line_image,
                (x_bottom, y_bottom),
                (x_top, y_top),
                (0, 255, 0),
                5
            )

    # RIGHT LANE FITTING
    if len(right_points) >= 2:

        x_points = [point[0] for point in right_points]
        y_points = [point[1] for point in right_points]

        m, b = np.polyfit(x_points, y_points, 1)

        print("Right fitted slope:", m)

        if abs(m) > 1e-6:

            x_bottom = int((y_bottom - b) / m)
            x_top = int((y_top - b) / m)

            cv2.line(
                line_image,
                (x_bottom, y_bottom),
                (x_top, y_top),
                (0, 255, 0),
                5
            )

    return line_image
