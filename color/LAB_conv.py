import cv2
import numpy as np
img = cv2.imread("image.jpg")

lab_img = cv2.cvtColor(img,cv2.COLOR_BGR2Lab)

l,a,b = cv2.split(lab_img)

cv2.imshow("L - channel",l)
cv2.imshow("A - channel",a)
cv2.imshow("B - channel",b)

cv2.waitKey(0)
cv2.destroyAllwindows()