# Student Result Management System

usn = input("Enter Student USN: ")
name = input("Enter Student Name: ")

marks = []
passed = True

print("\nEnter marks in five subjects:")

for i in range(5):
    subject_mark = int(input(f"Subject {i + 1}: "))
    marks.append(subject_mark)

    if subject_mark < 35:
        passed = False

print("\n----- STUDENT RESULT -----")
print("USN:", usn)
print("Name:", name)

if passed:
    print("Result: PASS")
else:
    print("Result: FAIL")
