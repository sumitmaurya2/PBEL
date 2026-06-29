# Q8 Broadcasting Example - Add 10 grace
# marks to all students.

import numpy as np

marks = np.array([50, 60, 70, 80])

new_marks = marks + 10

print("Original Marks:", marks)
marks = marks + 10 #if not want to create new array
print("Marks after Grace:", new_marks)