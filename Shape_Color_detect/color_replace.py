# -*- coding: UTF-8 -*-  
# @Time : 2023/8/17 10:18
# @File : color_replace.py
# @Software: PyCharm
import cv2
import numpy as np

# 读取输入图像
img = cv2.imread('imgs/icon.jpg')

# 定义要替换的颜色范围
lower = np.array([12, 0, 51])
upper = np.array([130, 248, 255])

# 在HSV空间中抠取颜色
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
mask = cv2.inRange(hsv, lower, upper)

# 定义替换后的颜色值
replace_color = [0, 0, 192]

# 对原图像和掩模进行位操作,获得替换后的图像
img[mask > 0] = replace_color

# 将图像转换回BGR空间
result = cv2.cvtColor(img, cv2.COLOR_HSV2BGR)
cv2.imshow('icon', result)
cv2.waitKey(0)
cv2.destroyAllWindows()
# 保存结果
cv2.imwrite('imgs/icon_result.jpg', result)
