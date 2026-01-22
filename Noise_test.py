import cv2
import numpy as numpy
import imgaug.augmenters as iaa
image=cv2.imread("source.jpg",cv2.IMREAD_GRAYSCALE)
gauss=cv2.GaussianBlur(image,(3,3),0)
aug=iaa.SaltAndPepper(p=0.05)
final=aug()

sobel_x=cv2.Sobel(gauss,cv2.CV_64F,1,0,ksize=3)
sobel_y=cv2.Sobel(gauss,cv2.CV_64F,0,1,ksize=3)
mag_sobel=cv2.magnitude(sobel_x,sobel_y)
sobel=cv2.convertScaleAbs(mag_sobel)

canny=cv2.Canny(gauss,100,200)

cv2.imshow("canny",canny)
cv2.imshow("sobel",sobel)
cv2.imshow("image",gauss)
cv2.waitKey(0)
cv2.destroyAllWindows()