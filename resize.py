from PIL import Image
import cv2
import numpy as np

Image.MAX_IMAGE_PIXELS = None  # disable Pillow safety limit
img = Image.open("./images/b-13346-1a-25.svs.jpeg")
img = img.resize((8000, 8000))  # adjust size
img.save("resized.jpg")

img = cv2.imread("resized.jpg")
# Optionally convert to BGR for OpenCV use
img = cv2.cvtColor(img, cv2.COLOR)

cv2.imwrite("output_gray.jpg", img)