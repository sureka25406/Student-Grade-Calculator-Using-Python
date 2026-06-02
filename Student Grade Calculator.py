s1 = int(input("Enter Subject 1 mark: "))
s2 = int(input("Enter Subject 2 mark: "))
s3 = int(input("Enter Subject 3 mark: "))
s4 = int(input("Enter Subject 4 mark: "))
s5 = int(input("Enter Subject 5 mark: "))

total = s1 + s2 + s3 + s4 + s5
average = total / 5

print("Total:", total)
print("Average:", average)

if average >= 90:
    print("Grade A")
elif average >= 75:
    print("Grade B")
elif average >= 60:
    print("Grade C")
elif average >= 40:
    print("Grade D")
else:
    print("Fail")