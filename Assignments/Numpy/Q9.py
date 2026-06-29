# Q9 Employee Salary Analysis - Highest,
# lowest, average, increment and sorting.

import numpy as np

salary = np.array([25000, 30000, 20000, 40000, 35000])

print("Highest Salary:", np.max(salary))

print("Lowest Salary:", np.min(salary))

print("Average Salary:", np.mean(salary))

salary = salary + 5000
print("After Increment:", salary)

print("Sorted Salary:", np.sort(salary))