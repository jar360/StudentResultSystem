# Student Result Management System

usn = input("Enter Student USN: ")
name = input("Enter Student Name: ")

marks = []
passed = True
total = 0
print("\nEnter marks in five subjects:")

for i in range(5):
    subject_mark = int(input(f"Subject {i + 1}: "))
    marks.append(subject_mark)

    if subject_mark < 35:
        passed = False
total = total + subject_mark
# Calculate percentage
percentage = (total / 500) * 100
print("\n----- STUDENT RESULT -----")
print("USN:", usn)
print("Name:", name)
print("Total Marks:", total, "/ 500")
print("Percentage: {:.2f}%".format(percentage))
if passed:
    print("Result: PASS")
else:
    print("Result: FAIL")
