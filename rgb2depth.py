# -*- coding: utf-8 -*
import cv2

if __name__ == "__main__":
    # 1.读取一张深度图
    img = cv2.imread("images/tree01.png")
        
    # 2.SIFT实例化
    orb = cv2.ORB_create() #可以选择不同特征点，见后者
    gray1 = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # 3.检测关键点
    kq1, dst1 = orb.detectAndCompute(gray1, None)

    
    # 4.绘制关键点
    cv2.drawKeypoints(img, kq1, img, (0, 0, 255),flags=3)  # flags=1 决定特征点的大小
    cv2.imwrite("images/tree01_orb.png", img)
    cv2.imshow("img", img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()