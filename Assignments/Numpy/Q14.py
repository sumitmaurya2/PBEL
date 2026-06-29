# Q14. Numbers 1 to 100, filtering, sums,
# reshape, row-wise and column-wise sums.pip show numpy

import numpy as np

a = np.arange(1, 101)

print("Total Sum:", np.sum(a))

b = a.reshape(10, 10)
print("Reshaped Array:")
print(b)

print("Row-wise Sum:", np.sum(b, axis=1))
print("Column-wise Sum:", np.sum(b, axis=0))