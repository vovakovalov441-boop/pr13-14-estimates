import os
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats
from block2_variants import sample, mean_interval, var_interval, TITLE

os.makedirs("graphics", exist_ok=True)


def wald(m, n, gamma):
    p = m / n
    z = stats.norm.ppf((1 + gamma) / 2)
    d = z * np.sqrt(p * (1 - p) / n)
    return p - d, p + d


def wilson(m, n, gamma):
    p = m / n
    z = stats.norm.ppf((1 + gamma) / 2)
    c = (p + z**2 / (2 * n)) / (1 + z**2 / n)
    d = z / (1 + z**2 / n) * np.sqrt(p * (1 - p) / n + z**2 / (4 * n**2))
    return c - d, c + d


print("Блок 1. Exp(λ = 0.04), M = 1000 вибірок, λ̂ = 1/x̄ (MoM = MLE)")
lam, M = 0.04, 1000
N_LIST = [5, 10, 20, 50, 100, 500, 1000, 5000, 10000]
np.random.seed(42)
bias, mse = [], []
print(f"{'n':>6} {'M[λ̂]':>9} {'Bias':>10} {'λ/(n-1)':>10} {'MSE':>12}")
for n in N_LIST:
    est = 1 / np.random.exponential(1 / lam, (M, n)).mean(axis=1)
    bias.append(est.mean() - lam)
    mse.append(np.mean((est - lam) ** 2))
    print(f"{n:>6} {est.mean():>9.5f} {bias[-1]:>10.6f} {lam / (n - 1):>10.6f} {mse[-1]:>12.3e}")

fig, ax = plt.subplots(1, 2, figsize=(11, 4.5))
ax[0].semilogx(N_LIST, bias, "o-", label=r"Bias($\hat{\lambda}$) за симуляцією")
ax[0].semilogx(N_LIST, [lam / (n - 1) for n in N_LIST], "--", color="red", label="теорія λ/(n−1)")
ax[0].axhline(0, color="gray", lw=0.8)
ax[0].set_xlabel("Обсяг вибірки n")
ax[0].set_ylabel(r"Bias($\hat{\lambda}$)")
ax[0].set_title(r"Зміщення оцінки $\hat{\lambda}$")
ax[0].legend()
ax[1].loglog(N_LIST, mse, "o-", color="green", label=r"MSE($\hat{\lambda}$)")
ax[1].set_xlabel("Обсяг вибірки n")
ax[1].set_ylabel(r"MSE($\hat{\lambda}$)")
ax[1].set_title("Середньоквадратична похибка")
ax[1].legend()
fig.suptitle("Блок 1. Оцінка λ показникового розподілу")
fig.tight_layout()
fig.savefig("graphics/block1_bias_mse.png", dpi=150)

print(f"\nБлок 2. Варіант 2: {TITLE}")
x = sample()
n = len(x)
print(f"n = {n}, x̄ = {x.mean():.4f}, S² = {np.var(x, ddof=1):.4f}, S = {np.std(x, ddof=1):.4f}")
for g in (0.95, 0.99):
    lo, hi = mean_interval(x, g)
    vlo, vhi = var_interval(x, g)
    print(f"γ = {g}: μ ∈ ({lo:.4f}; {hi:.4f}), ширина {hi - lo:.4f}")
    print(f"         σ² ∈ ({vlo:.4f}; {vhi:.4f}), ширина {vhi - vlo:.4f}")
    print(f"         σ ∈ ({np.sqrt(vlo):.4f}; {np.sqrt(vhi):.4f}), ширина {np.sqrt(vhi) - np.sqrt(vlo):.4f}")

print("\nБлок 3. Частка помилкових запитів: n = 500, m = 35")
m, n = 35, 500
z = stats.norm.ppf(0.975)
print(f"p̂ = {m / n}, z = {z:.4f}")
print("Інтервал Волда:   ({:.5f}; {:.5f})".format(*wald(m, n, 0.95)))
print("Інтервал Вілсона: ({:.5f}; {:.5f})".format(*wilson(m, n, 0.95)))
p = m / n
n_min = int(np.ceil(z**2 * p * (1 - p) / 0.01**2))
print(f"Мінімальний n для ε ≤ 0.01: {n_min}")
n_grid = np.arange(50, 5001)
width = 2 * z * np.sqrt(p * (1 - p) / n_grid)
for k in (50, 100, 500, 1000, 2500, 5000):
    print(f"n = {k}: Δ = {2 * z * np.sqrt(p * (1 - p) / k):.5f}")

plt.figure(figsize=(8, 4.5))
plt.plot(n_grid, width, label="Δ = 2z·√(p̂(1−p̂)/n)")
plt.axhline(0.02, color="red", ls="--", label="Δ = 2ε = 0,02")
plt.axvline(n_min, color="gray", ls=":", label=f"n = {n_min}")
plt.xlabel("Обсяг вибірки n")
plt.ylabel("Ширина інтервалу Δ")
plt.title("Блок 3. Ширина довірчого інтервалу для p (γ = 0,95, p̂ = 0,07)")
plt.grid(alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig("graphics/block3_width.png", dpi=150)

print("\nБлок 4. Варіант 4: конверсія A/B, n = 1000, m = 80")
m, n = 80, 1000
print(f"p̂ = {m / n}")
for g in (0.95, 0.99):
    lo, hi = wald(m, n, g)
    wlo, whi = wilson(m, n, g)
    print(f"γ = {g}: Волд ({lo:.5f}; {hi:.5f}), ширина {hi - lo:.5f}; "
          f"Вілсон ({wlo:.5f}; {whi:.5f}), ширина {whi - wlo:.5f}")
plt.show()
