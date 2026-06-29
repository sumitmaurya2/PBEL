# Q11 Product Inventory Management - Total
# inventory, row, column, max stock and flatten.


import numpy as np

inventory = np.array([[10, 20, 30],
                      [40, 50, 60],
                      [70, 80, 90]])

print("Total Inventory:", np.sum(inventory))

print("First Row:", inventory[0])

print("First Column:", inventory[:, 0])

print("Maximum Stock:", np.max(inventory))

print("Flatten:", inventory.flatten())