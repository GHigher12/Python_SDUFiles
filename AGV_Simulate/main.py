import numpy as np
import matplotlib.pyplot as plt


class PID:
    def __init__(self, Kp, Ki, Kd, output_limits=(-np.inf, np.inf)):
        self.Kp = Kp
        self.Ki = Ki
        self.Kd = Kd
        self.integral = 0
        self.prev_error = 0
        self.output_limits = output_limits

    def compute(self, error, dt):
        self.integral += error * dt
        derivative = (error - self.prev_error) / dt if dt > 0 else 0
        output = self.Kp * error + self.Ki * self.integral + self.Kd * derivative
        output = np.clip(output, *self.output_limits)
        self.prev_error = error
        return output


def simulate_magnetic_signal(t):
    """生成模拟磁导航信号：-8~8之间的整数"""
    if t < 5:
        return 0  # 直行
    elif t < 15:
        return min(8, int((t - 5) / 2))  # 逐渐右偏
    elif t < 25:
        return max(-8, -int((t - 15) / 2))  # 逐渐左偏
    else:
        return 0  # 恢复直行


def motor_dynamics(target_speed, current_speed, dt, time_constant=0.3):
    """模拟电机动态响应"""
    return current_speed + (target_speed - current_speed) * dt / time_constant


# 参数设置
dt = 0.1  # 时间步长
sim_time = 30  # 总仿真时间
v_base = 1.0  # 基准线速度 (m/s)
L = 0.5  # 轮距 (m)

# 初始化PID控制器
outer_pid = PID(Kp=0.8, Ki=0.05, Kd=0.2)  # 外环PID
inner_pid_left = PID(Kp=2.0, Ki=0.5, Kd=0.1, output_limits=(-5, 5))  # 左电机PID
inner_pid_right = PID(Kp=2.0, Ki=0.5, Kd=0.1, output_limits=(-5, 5))  # 右电机PID

# 初始化数据记录
time = []
magnetic_signal = []
v_left_actual, v_right_actual = 0.0, 0.0
v_left_target_hist = []
v_right_target_hist = []
v_left_actual_hist = []
v_right_actual_hist = []
omega_hist = []

# 仿真循环
for t in np.arange(0, sim_time, dt):
    # 1. 获取磁导航信号
    mag = simulate_magnetic_signal(t)

    # 2. 外环PID计算角速度
    omega = outer_pid.compute(mag, dt)

    # 3. 计算目标速度
    v_left_target = v_base + omega * L / 2
    v_right_target = v_base - omega * L / 2
    
    # 4. 内环PID控制电机
    u_left = inner_pid_left.compute(v_left_target - v_left_actual, dt)
    u_right = inner_pid_right.compute(v_right_target - v_right_actual, dt)

    # 5. 更新实际速度（模拟电机动态）
    v_left_actual = motor_dynamics(u_left, v_left_actual, dt)
    v_right_actual = motor_dynamics(u_right, v_right_actual, dt)

    # 记录数据
    time.append(t)
    magnetic_signal.append(mag)
    omega_hist.append(omega)
    v_left_target_hist.append(v_left_target)
    v_right_target_hist.append(v_right_target)
    v_left_actual_hist.append(v_left_actual)
    v_right_actual_hist.append(v_right_actual)

# 结果可视化
plt.figure(figsize=(12, 10))

# 磁导航信号
plt.subplot(3, 1, 1)
plt.plot(time, magnetic_signal, 'b-', label='Magnetic Signal')
plt.title('Magnetic Navigation Signal')
plt.ylabel('Deviation')
plt.grid(True)

# 角速度
plt.subplot(3, 1, 2)
plt.plot(time, omega_hist, 'g-', label='Angular Velocity')
plt.title('Outer Loop Output (Angular Velocity)')
plt.ylabel('rad/s')
plt.grid(True)

# 速度跟踪
plt.subplot(3, 1, 3)
plt.plot(time, v_left_target_hist, 'r--', label='Left Target')
plt.plot(time, v_left_actual_hist, 'r-', label='Left Actual')
plt.plot(time, v_right_target_hist, 'b--', label='Right Target')
plt.plot(time, v_right_actual_hist, 'b-', label='Right Actual')
plt.title('Wheel Speed Tracking')
plt.xlabel('Time (s)')
plt.ylabel('Speed (m/s)')
plt.legend()
plt.grid(True)

plt.tight_layout()
plt.show()