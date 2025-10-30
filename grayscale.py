import cv2

img = cv2.imread("resized.jpg")

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

cv2.imwrite("output_gray.jpg", gray)

