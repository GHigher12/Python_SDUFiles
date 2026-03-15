import numpy as np
import matplotlib.pyplot as plt

# 自适应双环PID控制器类
class AdaptiveDualLoopPID:
    def __init__(self):
        # 位置环初始参数
        self.Kp0_p = 0.8
        self.Ki0_p = 0.05
        self.Kd0_p = 0.1
        self.delta_Kp_p = 0.1
        self.delta_Ki_p = 0.01
        self.delta_Kd_p = 0.05

        # 速度环初始参数
        self.Kp0_v = 0.6
        self.Ki0_v = 0.02
        self.Kd0_v = 0.08
        self.delta_Kp_v = 0.08
        self.delta_Ki_v = 0.005
        self.delta_Kd_v = 0.03

        self.integral_p = 0
        self.prev_error_p = 0
        self.integral_v = 0
        self.prev_error_v = 0

    def update_position_loop(self, error_p, dt):
        # 自适应调整参数
        Kp_p = self.Kp0_p + self.delta_Kp_p * error_p
        Ki_p = self.Ki0_p + self.delta_Ki_p * self.integral_p
        Kd_p = self.Kd0_p + self.delta_Kd_p * (error_p - self.prev_error_p) / dt

        # PID计算
        self.integral_p += error_p * dt
        derivative = (error_p - self.prev_error_p) / dt
        output_p = Kp_p * error_p + Ki_p * self.integral_p + Kd_p * derivative

        # 限制积分饱和
        self.integral_p = np.clip(self.integral_p, -100, 100)
        self.prev_error_p = error_p
        return output_p, Kp_p, Ki_p, Kd_p

    def update_speed_loop(self, error_v, dt):
        # 自适应调整参数
        Kp_v = self.Kp0_v + self.delta_Kp_v * error_v
        Ki_v = self.Ki0_v + self.delta_Ki_v * self.integral_v
        Kd_v = self.Kd0_v + self.delta_Kd_v * (error_v - self.prev_error_v) / dt

        # PID计算
        self.integral_v += error_v * dt
        derivative = (error_v - self.prev_error_v) / dt
        output_v = Kp_v * error_v + Ki_v * self.integral_v + Kd_v * derivative

        self.prev_error_v = error_v
        return output_v, Kp_v, Ki_v, Kd_v

# 生成模拟磁导航数据（直线+曲线组合）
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

# 仿真参数
dt = 0.1  # 采样间隔
total_time = 30  # 总时长
time = np.arange(0, total_time, dt)
n = len(time)

# 生成模拟数据
magnetic_data = generate_magnetic_data(time)

# 初始化控制器
pid = AdaptiveDualLoopPID()

# 仿真循环
left_wheel_speed = []
right_wheel_speed = []
adjusted_data = []

# 记录PID参数变化
position_Kp, position_Ki, position_Kd = [], [], []
speed_Kp, speed_Ki, speed_Kd = [], [], []

base_speed = 0.6  # m/s
current_pos = 0

for i in range(n):
    # 位置环控制
    pos_error = -magnetic_data[i]  # 负反馈
    pos_output, Kp_p, Ki_p, Kd_p = pid.update_position_loop(pos_error, dt)

    # 记录位置环PID参数
    position_Kp.append(Kp_p)
    position_Ki.append(Ki_p)
    position_Kd.append(Kd_p)

    # 速度环控制（差速控制）
    speed_diff = pos_output * 0.3  # 转换为速度差
    left_speed = base_speed + speed_diff
    right_speed = base_speed - speed_diff

    # 限制电机速度范围
    left_speed = np.clip(left_speed, 0.3, 0.9)
    right_speed = np.clip(right_speed, 0.3, 0.9)

    # 记录速度环PID参数
    speed_error = base_speed - (left_speed + right_speed) / 2
    speed_output, Kp_v, Ki_v, Kd_v = pid.update_speed_loop(speed_error, dt)
    speed_Kp.append(Kp_v)
    speed_Ki.append(Ki_v)
    speed_Kd.append(Kd_v)

    # 记录数据
    adjusted_data.append(current_pos)
    left_wheel_speed.append(left_speed)
    right_wheel_speed.append(right_speed)

    # 更新位置（简单运动模型）
    current_pos += (left_speed - right_speed) * dt * 0.5

# 绘制图表
plt.figure(figsize=(12, 12))

# 磁导航数据曲线
plt.subplot(3, 1, 1)
plt.plot(time, magnetic_data, 'b-', label='Raw Magnetic Data')
plt.plot(time, adjusted_data, 'r--', label='Adjusted Position')
plt.axhline(y=3, color='gray', linestyle='--')
plt.axhline(y=-3, color='gray', linestyle='--')
plt.title('Magnetic Navigation Data')
plt.xlabel('Time (s)')
plt.ylabel('Deviation Value')
plt.ylim(-8, 8)
plt.grid(True)
plt.legend()

# 位置环PID参数变化曲线
plt.subplot(3, 1, 2)
plt.plot(time, position_Kp, 'r-', label='Kp_p')
plt.plot(time, position_Ki, 'g--', label='Ki_p')
plt.plot(time, position_Kd, 'b:', label='Kd_p')
plt.title('Position Loop PID Parameters')
plt.xlabel('Time (s)')
plt.ylabel('Parameter Value')
plt.grid(True)
plt.legend()

# 速度环PID参数变化曲线
plt.subplot(3, 1, 3)
plt.plot(time, speed_Kp, 'r-', label='Kp_v')
plt.plot(time, speed_Ki, 'g--', label='Ki_v')
plt.plot(time, speed_Kd, 'b:', label='Kd_v')
plt.title('Speed Loop PID Parameters')
plt.xlabel('Time (s)')
plt.ylabel('Parameter Value')
plt.grid(True)
plt.legend()

plt.tight_layout()
plt.show()

# 统计结果
max_deviation = max(np.abs(magnetic_data))
print(f"Maximum deviation: {max_deviation}mm")
print("直线段精度（前15秒）：", np.max(np.abs(magnetic_data[:30])))
print("曲线段精度（后15秒）：", np.max(np.abs(magnetic_data[30:])))