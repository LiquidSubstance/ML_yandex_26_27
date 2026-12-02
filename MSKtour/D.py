import numpy as np

a = np.array([1, 1, 1, 1])

stat = 0

for i in range(1000000):
    b = np.random.rand(4)
    for j in range(4):
        if a[j] == 0:
            if b[j] < 0.4:
                a[j] = 1
        else:
            if b[j] <= 0.2:
                a[j] = 0
    if i >= 500000:
        if a.sum() >= 3:
            stat += 1
print(stat / 500000)