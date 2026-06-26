# 6.    Ask the user to enter their marks and display their grade as per the following:
#     90+ → A
#     90–80 → B
#     80–70 → C
#     70 – 60 --> D
#     60 – 50 --> E
#     Below 50 → Fail

marks = float(input("Enter your marks: "))
if marks >= 90:
    print("Grade: A")
elif marks >= 80:
    print("Grade: B")
elif marks >= 70:
    print("Grade: C")
elif marks >= 60:
    print("Grade: D")
elif marks >= 50:
    print("Grade: E")
else:
    print("Grade: Fail")
