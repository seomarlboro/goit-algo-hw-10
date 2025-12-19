import matplotlib.pyplot as plt
import numpy as np

def f(x):
    return x ** 2

a, b = 0, 2

def monte_carlo(f, a, b, n=1000000):
    np.random.seed(42)
    x_rand = np.random.uniform(a, b, n)
    y_rand = np.random.uniform(0, f(b), n)
    under = np.sum(y_rand <= f(x_rand))
    integral = (b - a) * f(b) * (under / n)
    return integral

integral_mc = monte_carlo(f, a, b)
integral_analytical = (b**3 - a**3) / 3

print(f"\nРЕЗУЛЬТАТИ:\n")
print(f"Метод Монте-Карло: {integral_mc:.10f}")
print(f"Аналітичний (8/3): {integral_analytical:.10f}")
print(f"Відносна помилка:  {abs(integral_mc - integral_analytical)/integral_analytical*100:.6f}%\n")

x = np.linspace(-0.5, 2.5, 400)
plt.figure(figsize=(10, 6))
plt.plot(x, f(x), 'r', linewidth=2, label='f(x) = x²')
plt.fill_between(np.linspace(a, b), f(np.linspace(a, b)), alpha=0.3, label='Площа')
plt.axvline(x=a, color='gray', linestyle='--')
plt.axvline(x=b, color='gray', linestyle='--')
plt.xlabel('x')
plt.ylabel('f(x)')
plt.title(f'f(x) = x² від {a} до {b}')
plt.legend()
plt.grid()
plt.show()