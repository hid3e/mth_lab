import math
import time
import matplotlib.pyplot as plt

t1 = time.time()

# обычная функция
def f(x):
    return x * x

# F(x) = sqrt(x)
def F(x):
    return math.sqrt(x)

# простая функция fn
def fn(x, n):
    h = 3 / n

    if x == 4:
        k = n - 1
    else:
        k = int((x - 1) / h)

    a = 1 + k * h
    return a * a

# интеграл Лебега от fn по [1,4]
def int_l(n):
    s = 0
    h = 3 / n

    for k in range(n):
        a = 1 + k * h
        c = a * a
        s += c * h

    return s

# интеграл Лебега-Стилтьеса от fn по [1,4]
def int_ls(n):
    s = 0
    h = 3 / n

    for k in range(n):
        a = 1 + k * h
        b = a + h
        c = a * a
        s += c * (F(b) - F(a))

    return s

# точные значения
real_l = (4 ** 3 - 1 ** 3) / 3
real_ls = 31 / 5

print("Точный интеграл Лебега:")
print(real_l)
print()

print("Точный интеграл Лебега-Стилтьеса:")
print(real_ls)
print()

print("Интеграл Лебега от fn:")
for n in [10, 100, 1000]:
    val = int_l(n)
    print("n =", n, "->", val, "   ошибка =", abs(real_l - val))
print()

print("Интеграл Лебега-Стилтьеса от fn:")
for n in [50, 500, 5000]:
    val = int_ls(n)
    print("n =", n, "->", val, "   ошибка =", abs(real_ls - val))
print()

# графики
x = []
y = []

m = 500
for i in range(m + 1):
    xx = 1 + 3 * i / m
    x.append(xx)
    y.append(f(xx))

plt.plot(x, y, label="f(x)=x^2")

for n in [5, 10, 20]:
    y2 = []
    for xx in x:
        y2.append(fn(xx, n))
    plt.plot(x, y2, label="f" + str(n))

plt.xlim(1, 4)
plt.ylim(0, 17)
plt.grid(True)
plt.legend()
plt.title("Графики f и fn")


t2 = time.time()

print("Время работы:")
print(t2 - t1, "сек")
plt.show()
