import random
import scipy.integrate as spi

# --- Визначення функції ---
def f(x):
    return x ** 2

# Межі інтегрування
a = 0
b = 2

# --- Метод Монте-Карло ---
N = 1000000  # кількість випадкових точок
f_max = f(b)  # максимальне значення функції на [a, b]
count_under_curve = 0

for _ in range(N):
    x_rand = random.uniform(a, b)
    y_rand = random.uniform(0, f_max)
    if y_rand <= f(x_rand):
        count_under_curve += 1

rectangle_area = (b - a) * f_max
monte_carlo_result = rectangle_area * (count_under_curve / N)

print("Результат Монте-Карло:", monte_carlo_result)

# --- Перевірка через scipy.quad ---
result, error = spi.quad(f, a, b)
print("Результат quad:", result)
print("Оцінка похибки:", error)
