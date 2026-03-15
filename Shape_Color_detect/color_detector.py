import cv2
import numpy as np


def empty(a):
    pass

# cap = cv2.VideoCapture(0)
# path = './imgs/cube.jpg'
# path = './imgs/cube01.png'
cv2.namedWindow("TrackBars")
cv2.resizeWindow("TrackBars", 640, 240)
cv2.createTrackbar("Hue Min", "TrackBars", 0, 179, empty)
cv2.createTrackbar("Hue Max", "TrackBars", 179, 179, empty)
cv2.createTrackbar("Sat Min", "TrackBars", 0, 255, empty)
cv2.createTrackbar("Sat Max", "TrackBars", 255, 255, empty)
cv2.createTrackbar("Val Min", "TrackBars", 0, 255, empty)
cv2.createTrackbar("Val Max", "TrackBars", 255, 255, empty)
while True:
    # success, img = cap.read()
    img = cv2.imread("imgs/truth_map.jpg")
    imgHSV = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    h_min = cv2.getTrackbarPos("Hue Min", "TrackBars")
    h_max = cv2.getTrackbarPos("Hue Max", "TrackBars")
    s_min = cv2.getTrackbarPos("Sat Min", "TrackBars")
    s_max = cv2.getTrackbarPos("Sat Max", "TrackBars")
    v_min = cv2.getTrackbarPos("Val Min", "TrackBars")
    v_max = cv2.getTrackbarPos("Val Max", "TrackBars")
    print(h_min, h_max, s_min, s_max, v_min, v_max)  # 0 112 89 255 131 255  67 120 5 255 43 255blue
    lower = np.array([h_min, s_min, v_min])
    upper = np.array([h_max, s_max, v_max])
    mask = cv2.inRange(imgHSV, lower, upper)
    imgResult = cv2.bitwise_and(img, img, mask=mask)
    # imgall = np.hstack((img, imgHSV))
    # cv2.imshow('img', imgall)
    cv2.imshow('Mask', mask)
    cv2.imshow("result", imgResult)
    if cv2.waitKey(1) == 27:
        break
cap.release()
cv2.destroyAllWindows()
# 80 115 68
# 107 255 255
# 12 130 0 248 51 255