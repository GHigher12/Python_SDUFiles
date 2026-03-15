import cv2
import numpy as np
import math


def cv_show(name, img):
    cv2.imshow(name, img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


img = cv2.imread('./imgs/cube.jpg')
imgGray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
imgGauss = cv2.GaussianBlur(imgGray, (3, 3), 0)
# cv_show('Gauss', imgGauss)
imgCan = cv2.Canny(imgGauss, 20, 40)
# cv_show('Canny', imgCan)
kernel = np.ones((3, 3), np.uint8)
dilate = cv2.dilate(imgCan, kernel, iterations=2)
# cv_show('dilate', dilate)
contours, hierarchy = cv2.findContours(dilate.copy(), cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
# print(np.size(contours))
# print(type(contours[0][1]))
# print(len(contours[0][1]))
# print(contours)
contours = sorted(contours, key=cv2.contourArea, reverse=True)[:15]
for cnt in contours:
    xList = []
    yList = []
    epsion = cv2.arcLength(cnt, True)
    approx = cv2.approxPolyDP(cnt, 0.1 * epsion, True)
    # print(approx)
    x, y, w, h = cv2.boundingRect(approx)
    print(w, h)
    for i in approx:
        xList.append(i[0][0])
        yList.append(i[0][1])
    # print(w, h)
    xMin, xMax = min(xList), max(xList)
    yMin, yMax = min(yList), max(yList)
    if 100 <= w <= 150 and 100 <= h <= 150:  # cube.jpg
    # if 70 <= w <= 100 and 70 <= h <= 100:  # cube01.png
    # if 40 <= w <= 70 and 40 <= h <= 70:  # cube02.png
    # if 30 <= w <= 50 and 30 <= h <= 50:  # cube02.png
        cv2.rectangle(img, (xMin, yMin), (xMax, yMax), (0, 255, 0), 2)
        center_txt = "({}, {})".format((xMin + xMax) // 2, (yMin + yMax) // 2)
        cv2.putText(img, center_txt, ((xMin+xMax)//2, (yMin+yMax)//2), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)
        # group = img[yMin:yMax, xMin:xMax]
        # cv2.imwrite('./color_block/'+str(int(x+y))+'.png', group)
        # cv_show("group", group)
        # cv2.drawContours(img, [approx], -1, (0, 255, 0), 2)
cv_show('img', img)
