# 9.    Write a Python program that accepts the temperature in Celsius and prints whether it’s Cold, Warm, or Hot.

temperature = float(input("Enter the temperature in Celsius: "))
if temperature < 10:
    print("It's Cold.")
elif temperature < 25:
    print("It's Warm.")
else:
    print("It's Hot.")