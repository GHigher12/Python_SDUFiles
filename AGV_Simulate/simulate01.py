import numpy as np
import matplotlib.pyplot as plt
plt.rcParams['font.sans-serif'] = ['SimHei']

# PID 控制器类
class PID:
    def __init__(self, Kp, Ki, Kd, dt):
        self.Kp = Kp
        self.Ki = Ki
        self.Kd = Kd
        self.dt = dt

        self.prev_error = 0
        self.integral = 0

    def update(self, error):
        # PID 控制计算
        self.integral += error * self.dt
        derivative = (error - self.prev_error) / self.dt
        output = self.Kp * error + self.Ki * self.integral + self.Kd * derivative

        self.prev_error = error
        return output


# 模拟环境：电机运动模型
class Motor:
    def __init__(self, max_speed=10, min_speed=-10):
        self.position = 0
        self.speed = 0
        self.max_speed = max_speed
        self.min_speed = min_speed

    def move(self, speed, dt):
        self.speed = np.clip(speed, self.min_speed, self.max_speed)
        self.position += self.speed * dt
        return self.position


# 自适应双环 PID 控制器
class MagneticNavigationControl:
    def __init__(self, dt=0.1):
        # 外环 PID 控制器（位置）
        self.position_pid = PID(Kp=1.5, Ki=0.1, Kd=0.05, dt=dt)

        # 内环 PID 控制器（速度）
        self.speed_pid = PID(Kp=0.8, Ki=0.05, Kd=0.02, dt=dt)

        # 电机
        self.motor = Motor()

        self.dt = dt
        self.time = np.arange(0, 20, dt)  # 仿真时间
        self.position_setpoint = np.zeros_like(self.time)  # 位置设定值
        self.speed_setpoint = np.zeros_like(self.time)  # 速度设定值
        self.positions = []  # 电机位置
        self.speeds = []  # 电机速度

    def run(self):
        for t in range(len(self.time)):
            # 外环：根据磁导航位置调整目标位置（设定值）
            if t % 100 < 50:  # 模拟导航数据
                self.position_setpoint[t] = np.random.randint(-8, 9)  # 模拟磁导航偏差

            # 外环 PID 控制：位置误差
            position_error = self.position_setpoint[t] - self.motor.position
            self.speed_setpoint[t] = self.position_pid.update(position_error)  # 更新速度设定值

            # 内环 PID 控制：速度误差
            speed_error = self.speed_setpoint[t] - self.motor.speed
            speed = self.speed_pid.update(speed_error)  # 计算控制速度

            # 电机移动
            current_position = self.motor.move(speed, self.dt)
            self.positions.append(current_position)
            self.speeds.append(self.motor.speed)

        # 绘制结果
        self.plot_results()

    def plot_results(self):
        plt.figure(figsize=(12, 6))

        # 位置误差图
        plt.subplot(2, 1, 1)
        plt.plot(self.time, self.position_setpoint, label='目标位置')
        plt.plot(self.time, self.positions, label='实际位置', linestyle='--')
        plt.xlabel('时间 (秒)')
        plt.ylabel('位置')
        plt.title('磁导航控制位置误差')
        plt.legend()

        # 速度变化图
        plt.subplot(2, 1, 2)
        plt.plot(self.time, self.speeds, label='电机速度')
        plt.xlabel('时间 (秒)')
        plt.ylabel('速度')
        plt.title('电机速度变化')
        plt.legend()

        plt.tight_layout()
        plt.show()


# 创建并运行仿真
navigation_control = MagneticNavigationControl(dt=0.1)
navigation_control.run()
