import cv2
import numpy as np

im = cv2.imread('19.png')
height, width, channels = im.shape
new_im = np.ones((height, width, 4)) * 255
new_im[:, :, :3] = im
for i in range(height):
    for j in range(width):
        if new_im[i, j, :3].tolist() == [255.0, 255.0, 255.0]:
            new_im[i, j, :] = np.array([255.0, 255.0, 255.0, 0])
cv2.imwrite('tmp_transparent.png', new_im)
