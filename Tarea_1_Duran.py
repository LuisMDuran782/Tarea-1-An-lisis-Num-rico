import numpy as np
import matplotlib.pyplot as plt
from scipy import optimize


# "Tarea 1. Soluciones de ecuaciones"
# Luis Manuel Duran Naches
#Análisis Numérico


# EJERCICIO 1
# f(x) = x^2 - 5x + 6  (raíces 2 y 3)


def f1(x):
    return x**2 - 5*x + 6

x1 = np.linspace(0, 5, 400)

plt.figure()
plt.plot(x1, f1(x1))
plt.axhline(0)
plt.title("Ejercicio 1")
plt.grid(True)

r1_bis = optimize.bisect(f1, 1.5, 2.5)
r1_new = optimize.newton(f1, 2.5)
r1_sec = optimize.newton(f1, 1.5, x1=2.5)

print("E1 Bisección:", r1_bis)
print("E1 Newton:", r1_new)
print("E1 Secante:", r1_sec)
print()



# EJERCICIO 2
# f(x) = x^3 - 6x^2 + 11x - 6  (1,2,3)


def f2(x):
    return x**3 - 6*x**2 + 11*x - 6

x2 = np.linspace(0, 4, 400)

plt.figure()
plt.plot(x2, f2(x2))
plt.axhline(0)
plt.title("Ejercicio 2")
plt.grid(True)

r2_bis = optimize.bisect(f2, 0.5, 1.5)
r2_new = optimize.newton(f2, 1.5)
r2_sec = optimize.newton(f2, 0.5, x1=1.5)

print("E2 Bisección:", r2_bis)
print("E2 Newton:", r2_new)
print("E2 Secante:", r2_sec)
print()



# EJERCICIO 3
# f(x)= x^3 -5x^2e^{-x}+e^{-3x} , 0 ≤ x ≤ 2


def f3(x):
    return x**3 - 5*x**2*np.exp(-x) + np.exp(-3*x)

x3 = np.linspace(0, 2, 400)

plt.figure()
plt.plot(x3, f3(x3))
plt.axhline(0)
plt.title("Ejercicio 3")
plt.grid(True)

r3_bis = optimize.bisect(f3, 0, 0.5)
r3_new = optimize.newton(f3, 1)
r3_sec = optimize.newton(f3, 0.5, x1=1.5)

print("E3 Bisección:", r3_bis)
print("E3 Newton:", r3_new)
print("E3 Secante:", r3_sec)
print()



# EJERCICIO 4
# f(x) = cos(x) - x


def f4(x):
    return np.cos(x) - x

x4 = np.linspace(0, 1, 400)

plt.figure()
plt.plot(x4, f4(x4))
plt.axhline(0)
plt.title("Ejercicio 4")
plt.grid(True)

r4_bis = optimize.bisect(f4, 0, 1)
r4_new = optimize.newton(f4, 0.5)
r4_sec = optimize.newton(f4, 0.2, x1=0.8)

print("E4 Bisección:", r4_bis)
print("E4 Newton:", r4_new)
print("E4 Secante:", r4_sec)
print()



# EJERCICIO 5
# f(x) = e^x - 3x


def f5(x):
    return np.exp(x) - 3*x

x5 = np.linspace(0, 2, 400)

plt.figure()
plt.plot(x5, f5(x5))
plt.axhline(0)
plt.title("Ejercicio 5")
plt.grid(True)

r5_bis = optimize.bisect(f5, 0, 1)
r5_new = optimize.newton(f5, 0.5)
r5_sec = optimize.newton(f5, 0.1, x1=1)

print("E5 Bisección:", r5_bis)
print("E5 Newton:", r5_new)
print("E5 Secante:", r5_sec)
print()



# EJERCICIO 6
# f(x) = ln(x+1) - x


def f6(x):
    return np.log(x+1) - x

x6 = np.linspace(0, 1, 400)

plt.figure()
plt.plot(x6, f6(x6))
plt.axhline(0)
plt.title("Ejercicio 6")
plt.grid(True)

r6_bis = optimize.bisect(f6, 0, 1)
r6_new = optimize.newton(f6, 0.5)
r6_sec = optimize.newton(f6, 0.2, x1=0.8)

print("E6 Bisección:", r6_bis)
print("E6 Newton:", r6_new)
print("E6 Secante:", r6_sec)
print()



# EJERCICIO 7



def sistema7(vars):
    x,y = vars
    return [x**2 + y**2 - 4,
            x - y - 1]

sol7 = optimize.fsolve(sistema7,[1,1])
print("EJ7 Solución:", sol7)



# EJERCICIO 8


def sistema8(vars):
    x,y = vars
    return [x**2 - y -1,
            x - np.cos(y)]

sol8 = optimize.fsolve(sistema8,[0.5,0.5])
print("EJ8 Solución:", sol8)


# EJERCICIO 9


def sistema9(vars):
    x,y = vars
    return [x**3 + y - 6,
            y**3 - x - 4]

sol9 = optimize.fsolve(sistema9,[1,1])
print("EJ9 Solución:", sol9)



# EJERCICIO 10
# f(x) = x^4 - 3x^3 + 2


def f10(x):
    return x**4 - 3*x**3 + 2

x10 = np.linspace(-1,3,400)

plt.figure(figsize=(8,5))
plt.plot(x10,f10(x10))
plt.grid(True)
plt.title("Ejercicio 10")

minimo = optimize.minimize_scalar(f10)
print("EJ10 Mínimo en:", minimo.x)



# Mostrar todas las gráficas


plt.show()