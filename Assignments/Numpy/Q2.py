# Q2 Classroom Seating Arrangement - Create
# 1-12 array, reshape to 3x4, print second row and third column.

import numpy as np

seats = np.array(range(1, 13))
print("Seats:", seats) 
seats = seats.reshape(3, 4)
print("Reshaped Seats:", seats) 

print("Second Row:", seats[1, :])
print("Third Column:", seats[:, 2])
