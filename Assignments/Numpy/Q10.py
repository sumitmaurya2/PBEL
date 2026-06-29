# Q10 Temperature Monitoring System - Max,
# min, average, filter.

import numpy as np

temp = np.array([25, 30, 35, 40, 20, 28])

print("Maximum:", np.max(temp))

print("Minimum:", np.min(temp))

print("Average:", np.mean(temp))

print(temp[temp > 30])