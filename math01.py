import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import lagrange, BarycentricInterpolator
from pylab import mpl

mpl.rcParams["font.sans-serif"] = ["SimHei"]
x = np.array([466, 741, 950, 1422, 1634])
y = np.array([7.04, 4.28, 3.40, 2.54, 2.13])

# 创建多项式插值函数
f = BarycentricInterpolator(x, y)
params = np.polyfit(x, y, deg=4)
x_new = np.linspace(0, 2000, 10000)
y_new = f(x_new)
x_test = [500, 600, 1000]
for i in x_test:
    print("多项式插值:x = {}, y = {:.4f}".format(i, f(i)))

# 创建拉格朗日插值函数
f_lag = lagrange(x, y)
x_lag = np.linspace(0, 2000, 10000)
y_lag = f_lag(x_new)

for i in x_test:
    print("拉格朗日插值:x = {}, y = {:.4f}".format(i, f_lag(i)))

plt.plot(x, y, 'o', label='原始数据')
plt.plot(x_new, y_new, '-', label='多项式插值结果')
plt.plot(x_lag, y_lag, 'g--', label='拉格朗日插值结果')

plt.legend()
plt.show()