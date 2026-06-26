# 10.    Write a program to check if a person’s BMI value falls under Underweight, Normal, Overweight, or Obese.

weight = float(input("Enter your weight in kg: "))
height = float(input("Enter your height in meters: "))
bmi = weight / (height ** 2)

if bmi < 18.5:
    print("You are Underweight.")
elif 18.5 <= bmi < 25:
    print("You have a Normal weight.")
elif 25 <= bmi < 30:
    print("You are Overweight.")
else:
    print("You are Obese.")