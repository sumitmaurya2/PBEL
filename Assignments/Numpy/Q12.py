# Q12 Random Lottery System - Generate random
# numbers and analyze them.

import numpy as np

lottery = np.random.randint(1, 100, 10)

print("Random Numbers:", lottery)

print("Maximum:", np.max(lottery))
print("Minimum:", np.min(lottery))
print("Average:", np.mean(lottery))