import math
import time
import matplotlib.pyplot as plt

t1 = time.time()

# исходная функция f(x) на [0, 2]
def f(x):
    if x < 1:
        return 2 * x
    else:
        return 1


# коэффициенты общего ряда фурье
# своб член = a0/2 = 1
def a_o(n):
    return 2 * ((-1) ** n - 1) / (math.pi ** 2 * n ** 2)


def b_o(n):
    return -((-1) ** n + 1) / (math.pi * n)


# частичная сумма общего ряд
def S_o(x, N):
    s = 1.0
    for n in range(1, N + 1):
        s += a_o(n) * math.cos(math.pi * n * x)
        s += b_o(n) * math.sin(math.pi * n * x)
    return s


# коэффициенты ряда по кос 
# своб член = a0/2 = 1
def a_c(n):
    p1 = (2 / (math.pi * n)) * math.sin(math.pi * n / 2)
    p2 = (8 / (math.pi ** 2 * n ** 2)) * (math.cos(math.pi * n / 2) - 1)
    return p1 + p2


# частичная сумма ряда по кос
def S_c(x, N):
    s = 1.0
    for n in range(1, N + 1):
        s += a_c(n) * math.cos(math.pi * n * x / 2)
    return s


# коэффициенты ряда по син
def b_s(n):
    p1 = -(2 / (math.pi * n)) * (math.cos(math.pi * n / 2) + (-1) ** n)
    p2 = (8 / (math.pi ** 2 * n ** 2)) * math.sin(math.pi * n / 2)
    return p1 + p2


# частичная сумма ряда по син
def S_s(x, N):
    s = 0.0
    for n in range(1, N + 1):
        s += b_s(n) * math.sin(math.pi * n * x / 2)
    return s


# точки для графиков частичных сумм
m = 2000
x = []
for i in range(m + 1):
    x.append(-3 + 6 * i / m)  # от -3 до 3


# точки для исходной функции f на [0, 2]
xx = []
yy = []
mm = 1000
for i in range(mm + 1):
    xi = 2 * i / mm
    xx.append(xi)
    yy.append(f(xi))


# вывод нескольких коэф
print("Общий ряд (первые коэффициенты):")
for n in range(1, 6):
    print("n =", n, "  a_n =", round(a_o(n), 5), "  b_n =", round(b_o(n), 5))
print()

print("Ряд по косинусам:")
for n in range(1, 6):
    print("n =", n, "  a_n =", round(a_c(n), 5))
print()

print("Ряд по синусам:")
for n in range(1, 6):
    print("n =", n, "  b_n =", round(b_s(n), 5))
print()


# графики общего ряда
plt.figure(figsize=(10, 6))
plt.plot(xx, yy, "k", linewidth=2.5, label="f(x)")
for N in [3, 10, 30]:
    y = []
    for xi in x:
        y.append(S_o(xi, N))
    plt.plot(x, y, label="N = " + str(N))
plt.title("общий тригонометрический ряд фурье")
plt.xlabel("x")
plt.ylabel("y")
plt.legend()
plt.grid(True)
plt.ylim(-1.5, 3)
plt.savefig("obshch.png", dpi=100)
plt.close()


# графики ряда по кос
plt.figure(figsize=(10, 6))
plt.plot(xx, yy, "k", linewidth=2.5, label="f(x)")
for N in [3, 10, 30]:
    y = []
    for xi in x:
        y.append(S_c(xi, N))
    plt.plot(x, y, label="N = " + str(N))
plt.title("ряд фурье по косинусам")
plt.xlabel("x")
plt.ylabel("y")
plt.legend()
plt.grid(True)
plt.ylim(-0.5, 2.5)
plt.savefig("cos.png", dpi=100)
plt.close()


# графики ряда по син
plt.figure(figsize=(10, 6))
plt.plot(xx, yy, "k", linewidth=2.5, label="f(x)")
for N in [3, 10, 30]:
    y = []
    for xi in x:
        y.append(S_s(xi, N))
    plt.plot(x, y, label="N = " + str(N))
plt.title("ряд фурье по синусам")
plt.xlabel("x")
plt.ylabel("y")
plt.legend()
plt.grid(True)
plt.ylim(-2.5, 2.5)
plt.savefig("sin.png", dpi=100)
plt.close()


t2 = time.time()
print("время работы:", round(t2 - t1, 3), "сек")