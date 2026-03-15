import cv2
import numpy as np

img = cv2.imread('./imgs/cube.jpg')
# img = cv2.imread('./color_block/723.png')
img_hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
# 37 61 72 220 134 255 green
lower_green = np.array([37, 72, 134])
upper_green = np.array([61, 220, 255])
mask_green = cv2.inRange(img_hsv, lower_green, upper_green)

# mask_green = cv2.medianBlur(mask_green, 3)
kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (3, 3))
mask_green = cv2.erode(mask_green, kernel, iterations=3)
cnt_green, hierarchy = cv2.findContours(mask_green, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
print(len(cnt_green))
for c in cnt_green:
    (x, y, w, h) = cv2.boundingRect(c)
    cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 2)
    cv2.putText(img, "green", (x + 20, y + 50), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
# cv2.drawContours(img, cnt_green, -1, (0, 255, 0), 2)

# 24 34 37 255 167 255 yellow
lower_yellow = np.array([24, 37, 167])
upper_yellow = np.array([34, 255, 255])
mask_yellow = cv2.inRange(img_hsv, lower_yellow, upper_yellow)
# mask_yellow = cv2.medianBlur(mask_yellow, 3)
kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (3, 3))
mask_yellow = cv2.erode(mask_yellow, kernel, iterations=3)
cnt_yellow, hierarchy = cv2.findContours(mask_yellow, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
print(len(cnt_yellow))
for c in cnt_yellow:
    (x, y, w, h) = cv2.boundingRect(c)
    cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 2)
    cv2.putText(img, "yellow", (x + 20, y + 50), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
# cv2.drawContours(img, cnt_yellow, -1, (0, 255, 0), 2)

# 69 117 18 179 44 208 blue
lower_blue = np.array([69, 18, 44])
upper_blue = np.array([117, 179, 208])
mask_blue = cv2.inRange(img_hsv, lower_blue, upper_blue)
# imgResult = cv2.bitwise_and(img, img, mask=mask_blue)
# mask_blue = cv2.medianBlur(mask_blue, 3)
kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (3, 3))
mask_blue = cv2.erode(mask_blue, kernel, iterations=3)
cnt_blue, hierarchy = cv2.findContours(mask_blue, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
print(len(cnt_blue))
for c in cnt_blue:
    (x, y, w, h) = cv2.boundingRect(c)
    cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 2)
    cv2.putText(img, "blue", (x + 20, y + 50), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
# cv2.drawContours(img, cnt_blue, -1, (0, 255, 0), 2)

# 0 57 189 255 177 255 red
lower_red = np.array([0, 189, 177])
upper_red = np.array([57, 255, 255])
mask_red = cv2.inRange(img_hsv, lower_red, upper_red)
imgResult = cv2.bitwise_and(img, img, mask=mask_red)
mask_red = cv2.medianBlur(mask_red, 3)
# kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (3, 3))
# mask_red = cv2.erode(mask_red, kernel, iterations=3)
cnt_red, hierarchy = cv2.findContours(mask_red, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
print(len(cnt_red))
for c in cnt_red:
    (x, y, w, h) = cv2.boundingRect(c)
    cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 2)
    cv2.putText(img, "red", (x + 20, y + 50), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
# cv2.drawContours(img, cnt_red, -1, (0, 255, 0), 2)

# kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (3, 3))
# mask = cv2.erode(mask, kernel, iterations=3)
img_all = np.hstack((img, img_hsv))
# cv2.imshow('mask_red', mask_red)
# cv2.imshow('mask_blue', mask_blue)
# cv2.imshow('mask_yellow', mask_yellow)
# cv2.imshow('mask_green', mask_green)
cv2.imshow('img', img)
cv2.waitKey(0)
cv2.destroyAllWindows()
