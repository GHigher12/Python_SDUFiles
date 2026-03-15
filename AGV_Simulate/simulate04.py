import numpy as np
import pandas as pd

# 仿真参数
dt = 0.1  # 采样间隔
total_time = 30  # 总时长
time = np.arange(0, total_time, dt)

# 生成模拟磁导航数据
def generate_magnetic_data(time):
    data = []
    for t in time:
        if t < 15:  # 前15秒直线行驶
            noise = np.random.normal(0, 0.3)
            val = 1.5 * np.sin(0.5 * t) + noise
        else:  # 后15秒曲线行驶
            noise = np.random.normal(0, 0.6)
            val = 4 * np.sin(0.8 * t) + noise
        data.append(np.clip(int(round(val)), -8, 8))
    return np.array(data)

magnetic_data = generate_magnetic_data(time)

# 初始化轮速数据 (模拟)
left_wheel_speed = np.random.uniform(0.3, 0.9, len(time))
right_wheel_speed = np.random.uniform(0.3, 0.9, len(time))

# 将数据按时间每0.5秒进行分割
time_step = 1
time_half_second = np.arange(0, total_time, time_step)

# 提取每0.5秒的磁导航数据和轮速数据
magnetic_data_resampled = np.interp(time_half_second, time, magnetic_data)
left_wheel_speed_resampled = np.interp(time_half_second, time, left_wheel_speed)
right_wheel_speed_resampled = np.interp(time_half_second, time, right_wheel_speed)

# 创建DataFrame
data_dict = {
    "Time (s)": time_half_second,
    "Magnetic Deviation": magnetic_data_resampled,
    "Left Wheel Speed (m/s)": left_wheel_speed_resampled,
    "Right Wheel Speed (m/s)": right_wheel_speed_resampled
}

df = pd.DataFrame(data_dict)
# 保留四位有效数字的速度数据
df["Left Wheel Speed (m/s)"] = df["Left Wheel Speed (m/s)"].round(4)
df["Right Wheel Speed (m/s)"] = df["Right Wheel Speed (m/s)"].round(4)
# 保存为Excel文件
file_path = "magnetic_navigation_data.xlsx"
df.to_excel(file_path, index=False)


