# 17. Write a program that prints numbers from 1 to 50 but skips multiples of 5 using continue.

for i in range(1, 51):
    if i % 5 == 0:
        continue
    print(i)