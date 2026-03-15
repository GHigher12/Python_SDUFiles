import pyrealsense2 as rs
import numpy as np
import cv2
import time
import os

pipeline = rs.pipeline()

#Create a config并配置要流​​式传输的管道
config = rs.config()
config.enable_stream(rs.stream.depth, 640, 480, rs.format.z16, 30)
config.enable_stream(rs.stream.color, 640, 480, rs.format.bgr8, 15)

profile = pipeline.start(config)

depth_sensor = profile.get_device().first_depth_sensor()
depth_scale = depth_sensor.get_depth_scale()
print("Depth Scale is: " , depth_scale)

align_to = rs.stream.color
align = rs.align(align_to)

# 按照日期创建文件夹
save_path = os.path.join(os.getcwd(), "out",)
os.mkdir(save_path)
os.mkdir(os.path.join(save_path, "rgb"))
os.mkdir(os.path.join(save_path, "depth"))

# 保存的图片和实时的图片界面
cv2.namedWindow("live", cv2.WINDOW_AUTOSIZE)
#cv2.namedWindow("save", cv2.WINDOW_AUTOSIZE)
saved_color_image = None # 保存的临时图片
saved_depth_mapped_image = None
saved_count = 0
timestamp_rgb_path = os.path.join(save_path, "rgb.txt")
timestamp_rgb = open(timestamp_rgb_path, "w")
timestamp_depth_path = os.path.join(save_path, "depth.txt")
timestamp_depth = open(timestamp_depth_path, "w")
spat_filter = rs.spatial_filter()          # Spatial    - edge-preserving spatial smoothing
temp_filter = rs.temporal_filter()         # Temporal   - reduces temporal noise
hole_filling_filter = rs.hole_filling_filter()

# 主循环
try:
    while True:
        frames = pipeline.wait_for_frames()
        current_time = time.time()  # 获取当前时间戳，返回值是一个浮点数，表示从epoch以来的秒数
        formatted_time = "{:.6f}".format(current_time)  # 格式化时间戳，保留6位小数
        aligned_frames = align.process(frames)

        aligned_depth_frame = aligned_frames.get_depth_frame()
        
        if True:
            aligned_depth_frame = spat_filter.process(aligned_depth_frame)
            # 应用时间滤波器
            aligned_depth_frame = temp_filter.process(aligned_depth_frame)
            # 应用空洞填充滤波器
            aligned_depth_frame = hole_filling_filter.process(aligned_depth_frame)
            aligned_depth_frame = spat_filter.process(aligned_depth_frame)
            # 应用时间滤波器
            aligned_depth_frame = temp_filter.process(aligned_depth_frame)
            # 应用空洞填充滤波器
            aligned_depth_frame = hole_filling_filter.process(aligned_depth_frame)          
            aligned_depth_frame = spat_filter.process(aligned_depth_frame)
            # 应用时间滤波器
            aligned_depth_frame = temp_filter.process(aligned_depth_frame)
            # 应用空洞填充滤波器
            aligned_depth_frame = hole_filling_filter.process(aligned_depth_frame)
            aligned_depth_frame = spat_filter.process(aligned_depth_frame)
            # 应用时间滤波器
            aligned_depth_frame = temp_filter.process(aligned_depth_frame)
            # 应用空洞填充滤波器
            aligned_depth_frame = hole_filling_filter.process(aligned_depth_frame)
            aligned_depth_frame = spat_filter.process(aligned_depth_frame)
            # 应用时间滤波器
            aligned_depth_frame = temp_filter.process(aligned_depth_frame)
            # 应用空洞填充滤波器
            aligned_depth_frame = hole_filling_filter.process(aligned_depth_frame)
            aligned_depth_frame = spat_filter.process(aligned_depth_frame)
            # 应用时间滤波器
            aligned_depth_frame = temp_filter.process(aligned_depth_frame)
            # 应用空洞填充滤波器
            aligned_depth_frame = hole_filling_filter.process(aligned_depth_frame)
            aligned_depth_frame = spat_filter.process(aligned_depth_frame)
            # 应用时间滤波器
            aligned_depth_frame = temp_filter.process(aligned_depth_frame)
            # 应用空洞填充滤波器
            aligned_depth_frame = hole_filling_filter.process(aligned_depth_frame)
        color_frame = aligned_frames.get_color_frame()

        if not aligned_depth_frame or not color_frame:
            continue

        depth_data = np.asanyarray(aligned_depth_frame.get_data())

        depth_image = np.asanyarray(aligned_depth_frame.get_data())
        color_image = np.asanyarray(color_frame.get_data())
        depth_mapped_image = cv2.applyColorMap(cv2.convertScaleAbs(depth_image, alpha=0.03), cv2.COLORMAP_JET)
        cv2.imshow("live", np.hstack((color_image, depth_mapped_image)))
        key = cv2.waitKey(30)

        # s 保存图片
        #if key & 0xFF == ord('s'):
        saved_color_image = color_image
        saved_depth_mapped_image = depth_mapped_image
        #print(depth_data.max(),depth_data.min())
            # 彩色图片保存为png格式
        #cv2.imwrite(os.path.join((save_path), "rgb", "{}.png".format(saved_count)), saved_color_image)
            # 深度信息由采集到的float16直接保存为npy格式
        #cv2.imwrite(os.path.join((save_path), "depth", "{}.png".format(saved_count)), depth_data)
        timestamp_rgb.write(f"{formatted_time} rgb/{formatted_time}.png\n")
        timestamp_depth.write(f"{formatted_time} depth/{formatted_time}.png\n")
        cv2.imwrite(os.path.join(save_path, "rgb", f"{formatted_time}.png"), saved_color_image)
        cv2.imwrite(os.path.join(save_path, "depth", f"{formatted_time}.png"), depth_data)
        #np.save(os.path.join((save_path), "depth", "{}".format(saved_count)), depth_data)
        #color_path =  os.path.join(save_path, 'color' + str(saved_count) + '.png')
        #depth_path =  os.path.join(save_path, 'depth' + str(saved_count) + '.png')
        #cv2.imwrite(color_path,saved_color_image) # color_image.shape (720, 1280, 3) uint8
        #cv2.imwrite(depth_path,depth_data) 
        saved_count+=1
        #cv2.imshow("save", np.hstack((saved_color_image, saved_depth_mapped_image)))

        # q 退出
        if key & 0xFF == ord('q') or key == 27:
            cv2.destroyAllWindows()
            break    
finally:
    pipeline.stop()
