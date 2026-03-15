import numpy as np
import matplotlib.pyplot as plt


# ================== 创新点1：带自适应和抗饱和的PID类 ==================
class AdvancedPID:
    def __init__(self, Kp, Ki, Kd, output_limits=(-np.inf, np.inf)):
        self.Kp = Kp  # 基础P参数
        self.Ki = Ki  # 基础I参数
        self.Kd = Kd  # 基础D参数
        self.adaptive_gain = 0.2  # 自适应调节系数（创新点）
        self.integral = 0
        self.prev_error = 0
        self.output_limits = output_limits
        self.integral_limit = 10  # 积分抗饱和阈值（创新点）

    def compute(self, error, dt, feedforward=0):
        # 动态调整P参数：误差越大，P增益越高（创新点）
        adaptive_Kp = self.Kp * (1 + self.adaptive_gain * abs(error))

        # 积分项抗饱和处理（创新点）
        if abs(self.integral) < self.integral_limit:
            self.integral += error * dt
        else:
            self.integral = np.sign(self.integral) * self.integral_limit

        derivative = (error - self.prev_error) / dt if dt > 0 else 0

        # 前馈补偿叠加（创新点）
        output = adaptive_Kp * error + self.Ki * self.integral + self.Kd * derivative + feedforward
        output = np.clip(output, *self.output_limits)
        self.prev_error = error
        return output


# ================== 创新点2：路径曲率前馈生成器 ==================
class FeedforwardGenerator:
    def __init__(self, wheelbase):
        self.wheelbase = wheelbase
        self.prev_curvature = 0

    def compute(self, curvature, v_base):
        """根据路径曲率生成前馈角速度"""
        # 前馈公式：ω_ff = v * curvature（创新点）
        return v_base * curvature


# ================== 模拟数据生成 ==================
def simulate_magnetic_signal(t):
    """生成带有曲率信息的磁导航信号"""
    if t < 5:
        return {'deviation': 0, 'curvature': 0}  # 直行
    elif t < 15:
        return {'deviation': 8, 'curvature': 0.15}  # 右急弯（高曲率）
    elif t < 25:
        return {'deviation': -5, 'curvature': 0.08}  # 左缓弯（低曲率）
    else:
        return {'deviation': 0, 'curvature': 0}  # 恢复直行


# ================== 电机动态模型 ==================
def motor_dynamics(target_speed, current_speed, dt, time_constant=0.3):
    return current_speed + (target_speed - current_speed) * dt / time_constant


# ================== 主程序 ==================
dt = 0.1
sim_time = 30
v_base = 1.0
L = 0.5

# 初始化控制器（带创新功能）
outer_pid = AdvancedPID(Kp=0.8, Ki=0.05, Kd=0.2)
inner_pid_left = AdvancedPID(Kp=2.0, Ki=0.5, Kd=0.1, output_limits=(-5, 5))
inner_pid_right = AdvancedPID(Kp=2.0, Ki=0.5, Kd=0.1, output_limits=(-5, 5))
feedforward = FeedforwardGenerator(wheelbase=L)

# 数据记录
data = {
    'time': [],
    'deviation': [],
    'curvature': [],
    'omega': [],
    'omega_ff': [],
    'v_left_target': [],
    'v_right_target': [],
    'v_left_actual': [],
    'v_right_actual': [],
    'Kp_outer': []
}

v_left_actual, v_right_actual = 0.0, 0.0

for t in np.arange(0, sim_time, dt):
    # 获取导航信号（含曲率信息）
    nav_data = simulate_magnetic_signal(t)

    # 创新点：前馈计算
    omega_ff = feedforward.compute(nav_data['curvature'], v_base)

    # 外环控制（叠加前馈）
    omega_fb = outer_pid.compute(nav_data['deviation'], dt)
    omega_total = omega_fb + omega_ff

    # 目标速度计算
    v_left_target = v_base + omega_total * L / 2
    v_right_target = v_base - omega_total * L / 2

    # 内环控制
    u_left = inner_pid_left.compute(v_left_target - v_left_actual, dt)
    u_right = inner_pid_right.compute(v_right_target - v_right_actual, dt)

    # 更新实际速度
    v_left_actual = motor_dynamics(u_left, v_left_actual, dt)
    v_right_actual = motor_dynamics(u_right, v_right_actual, dt)

    # 记录数据（包含创新参数）
    data['time'].append(t)
    data['deviation'].append(nav_data['deviation'])
    data['curvature'].append(nav_data['curvature'])
    data['omega'].append(omega_total)
    data['omega_ff'].append(omega_ff)
    data['v_left_target'].append(v_left_target)
    data['v_right_target'].append(v_right_target)
    data['v_left_actual'].append(v_left_actual)
    data['v_right_actual'].append(v_right_actual)
    data['Kp_outer'].append(outer_pid.Kp * (1 + outer_pid.adaptive_gain * abs(nav_data['deviation'])))

# ================== 创新性可视化 ==================
plt.figure(figsize=(14, 12))

# 创新点1：自适应参数变化
plt.subplot(4, 1, 1)
plt.plot(data['time'], data['Kp_outer'], 'm-', label='Adaptive Kp')
plt.title('Adaptive Outer Loop Kp')
plt.ylabel('Proportional Gain')
plt.grid(True)

# 创新点2：前馈补偿效果
plt.subplot(4, 1, 2)
plt.plot(data['time'], data['omega'], 'g-', label='Total Omega')
plt.plot(data['time'], data['omega_ff'], 'b--', label='Feedforward Omega')
plt.title('Angular Velocity with Feedforward')
plt.ylabel('rad/s')
plt.legend()
plt.grid(True)

# 修正后的偏差显示
plt.subplot(4, 1, 3)
plt.plot(data['time'], data['deviation'], 'r-', label='Deviation')  # 正确写法
plt.title('Lateral Deviation')
plt.ylabel('Magnetic Signal')
plt.grid(True)

# 创新点3：抗饱和速度跟踪
plt.subplot(4, 1, 4)
plt.plot(data['time'], data['v_left_target'], 'r--', label='Left Target')
plt.plot(data['time'], data['v_left_actual'], 'r-', label='Left Actual')
plt.plot(data['time'], data['v_right_target'], 'b--', label='Right Target')
plt.plot(data['time'], data['v_right_actual'], 'b-', label='Right Actual')
plt.title('Wheel Speed Tracking with Anti-Windup')
plt.xlabel('Time (s)')
plt.ylabel('Speed (m/s)')
plt.legend()
plt.grid(True)

plt.tight_layout()
plt.show()