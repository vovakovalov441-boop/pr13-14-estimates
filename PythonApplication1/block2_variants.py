import numpy as np
from scipy import stats

TITLE = "DB server RAM, MB"
N, MEAN, STD = 80, 2048.0, 210.5


def sample():
    np.random.seed(42)
    return np.random.normal(MEAN, STD, N)


def mean_interval(x, gamma):
    n = len(x)
    return stats.t.interval(gamma, n - 1, loc=np.mean(x), scale=np.std(x, ddof=1) / np.sqrt(n))


def var_interval(x, gamma):
    n = len(x)
    S2 = np.var(x, ddof=1)
    a = 1 - gamma
    return (n - 1) * S2 / stats.chi2.ppf(1 - a / 2, n - 1), (n - 1) * S2 / stats.chi2.ppf(a / 2, n - 1)