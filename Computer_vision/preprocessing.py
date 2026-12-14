import cv2
import numpy as np
from Region_Of_Intrest import roi

road_image = cv2.imread("image_test/Road.png")
gray_image = cv2.cvtColor(road_image, cv2.COLOR_RGB2GRAY)
blurred_image = cv2.GaussianBlur(gray_image,(5,5),0)
cv2.imshow("Original image",road_image)
cv2.waitKey (0)
cv2.imshow("Gray image",gray_image)
cv2.waitKey(0)
cv2.imshow("Blurred image",blurred_image)
cv2.waitKey(0)
Canny_Edgeimage = cv2.Canny(blurred_image,50,150)
cv2.imshow("Canny Edge Detectors",Canny_Edgeimage)
cv2.waitKey(0)
img_roi = roi(Canny_Edgeimage)
cv2.imshow("ROI",img_roi)
cv2.waitKey(0)
from Hough_Transform  import HT
hough_img = HT(img_roi,road_image)
cv2.imshow("Hough Transform",hough_img)
cv2.waitKey(0)
from Lane_Markings import Lane
Lane = Lane(img_roi,road_image)
cv2.imshow("Lane",Lane)
cv2.waitKey(0) 