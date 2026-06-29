# Q13 Exam Result Comparison - Compare
# arrays, differences, averages and broadcasting.

import numpy as np

exam1 = np.array([60, 70, 80, 90])
exam2 = np.array([65, 75, 78, 95])

print("Comparison:", exam1 == exam2)
print("Difference:", exam2 - exam1)
print("Average of Exam 1:", np.mean(exam1))
print("Average of Exam 2:", np.mean(exam2))

exam1 = exam1 + 5
print("Exam 1 after Grace Marks:", exam1)