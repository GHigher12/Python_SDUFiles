import matplotlib.pyplot as plt


def fun(x, y):
    return 2*x+y


def eluer(step, h, fun, x, y):
    x, y = x.copy(), y.copy()
    for i in range(step):
        y[i+1] = round(y[i] + h * fun(x[i],y[i]), 6)

    return y

def improve_euler(step,h,fun,x,y):
    x, y = x.copy(), y.copy()
    for i in range(step):
        y[i+1] = round(y[i] + h/2 * (fun(x[i],y[i]) + fun(x[i+1], y[i]+h*(fun(x[i], y[i])))), 6)
    return y


def order_2_runge_kutta(step,h,fun,x,y):
    x, y = x.copy(), y.copy()
    k1,k2 = [[0 for i in range(step)] for i in range(2)]
    for i in range(step):
        k1[i] = fun(x[i],y[i])
        k2[i] = fun(x[i]+h,y[i]+h*k1[i])
        y[i+1] = round(y[i] + 1/2 * h * (k1[i]+k2[i]), 6)
    return y

def order_3_runge_kutta(step,h,fun,x,y):
    x, y = x.copy(), y.copy()
    k1,k2,k3 = [[0 for i in range(step)] for i in range(3)]
    for i in range(step):
        k1[i] = fun(x[i],y[i])
        k2[i] = fun(x[i]+0.5*h,y[i]+0.5*h*k1[i])
        k3[i] = fun(x[i]+0.5*h,y[i]+2*h*k2[i]-h*k1[i])
        y[i+1] =round(y[i] + 1/6 * h * (k1[i]+4*k2[i]+k3[i]), 6)
    return y

def order_4_runge_kutta(step,h,fun,x,y):
    x, y = x.copy(), y.copy()
    k1,k2,k3,k4 = [[0 for i in range(step)] for i in range(4)]
    for i in range(step):
        k1[i] = fun(x[i],y[i])
        k2[i] = fun(x[i]+0.5*h,y[i]+0.5*h*k1[i])
        k3[i] = fun(x[i]+0.5*h,y[i]+0.5*h*k2[i])
        k4[i] = fun(x[i]+h,y[i]+h*k3[i])
        y[i+1] = round(y[i] + 1/6 * h * (k1[i]+2*k2[i]+2*k3[i]+k4[i]), 6)
    return y

x0, y0 = 0, 1
h = 0.1
xn = 1
n = int((xn-x0)/h)
x_list = [round(x0 + h * i, 3) for i in range(n+1)]
y_list = [y0 if i == 0 else 0 for i in range(n+1)]
y_eluer = eluer(n, h, fun, x_list, y_list)
y_improve = improve_euler(n, h, fun, x_list, y_list)
y_2_rk = order_2_runge_kutta(n, h, fun, x_list, y_list)
y_3_rk = order_3_runge_kutta(n, h, fun, x_list, y_list)
y_4_rk = order_4_runge_kutta(n, h, fun, x_list, y_list)
plt.plot(x_list, y_eluer, linestyle='-', color="red")
plt.plot(x_list, y_improve, linestyle='--', color="green")
plt.plot(x_list, y_2_rk, marker='o', color="orange")
plt.plot(x_list, y_3_rk, marker='*', color="black")
plt.plot(x_list, y_4_rk, color="blue")
plt.legend(['eluer', 'improve_euler', '2-runge-kutta', '3-runge-kutta', '4-runge-kutta'], loc='upper left')
print("x:", x_list)
print("eluer:", y_eluer)
print("improve_euler:", y_improve)
print("2-runge-kutta:", y_2_rk)
print("3-runge-kutta:", y_3_rk)
print("4-runge-kutta:", y_4_rk)
plt.show()