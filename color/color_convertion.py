import cv2
import numpy as np
image=cv2.imread("image.png")
image=cv2.resize(image,(300,300))
cv2.imshow("Image",image)
red=image[ :, :, 0]
green=image[ :, :, 1]
blue=image[ :, :, 2]
hsv_img = cv2.cvtColor(image,cv2.COLOR_BGR2HSV)

h,s,v = cv2.split(hsv_img)

cv2.imshow("h - channel",h)
cv2.imshow("s - channel",s)
cv2.imshow("v - channel",v)


lab_img = cv2.cvtColor(image,cv2.COLOR_BGR2Lab)

l,a,b = cv2.split(lab_img)

cv2.imshow("L - channel",l)
cv2.imshow("A - channel",a)
cv2.imshow("B - channel",b)

cv2.imshow("Red_image",red)
cv2.imshow("Green_image",green)
cv2.imshow("Blue_image",blue)


_,Global=cv2.threshold(red,200,255,cv2.THRESH_BINARY)
cv2.imshow("Segmentation",Global)

cv2.waitKey(0)
cv2.destroyAllwindows()