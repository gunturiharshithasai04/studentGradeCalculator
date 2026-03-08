name = input("Enter student name: ")
maths = int(input("Maths marks: "))
science = int(input("Science marks: "))
english = int(input("English marks: "))
total = maths + science + english
percentage = total / 3
if percentage >= 90: grade = 'A+'
elif percentage >= 75: grade = 'A'
elif percentage >= 60: grade = 'B'
else: grade = 'C'
print(f"{name} scored {total} marks, {percentage:.2f}% and Grade {grade}")