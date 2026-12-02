import numpy as np

weights = np.array([1, 1, 1, 2, 2, 3, 3, 3, 3, 3, 3, 2, 2, 1, 1, 1], dtype=float)
weights /= 32
a = np.arange(0, 16) ** 2
print(np.sum(a * weights))