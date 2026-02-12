import cv2
import numpy as np
img = cv2.imread("image.jpg")

hsv_img = cv2.cvtColor(img,cv2.COLOR_BGR2HSV)

h,s,v = cv2.split(hsv_img)

cv2.imshow("h - channel",h)
cv2.imshow("s - channel",s)
cv2.imshow("v - channel",v)

_,Global=cv2.threshold(h,127,255,cv2.THRESH_BINARY)
cv2.imshow("Segmentation",Global)
cv2.waitKey(0)
cv2.destroyAllwindows()