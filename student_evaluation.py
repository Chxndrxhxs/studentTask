print("*** Student Personal Information ***")

name = input("Enter Student Name: ")
age = int(input("Enter Student Age: "))
mobile_number = input("Enter Student Mobile Number: ")
email_id = input("Enter Student Email: ")
department = input("Enter Student Department: ")
roll_number = input("Enter Roll Number: ")
city = input("Enter City: ")

print("\n*** Student Marks ***")
pythonmarks = int(float(input("Enter Python Marks: ")))
java = int(float(input("Enter Java Marks: ")))
database = int(float(input("Enter Data Base Marks: ")))
data_science = int(float(input("Enter Data Science: ")))
web_development = int(float(input("Enter Web Development: ")))

total_marks = pythonmarks + java + database + data_science + web_development
average_marks = total_marks / 5

all_passed = pythonmarks >= 35 and java >= 35 and database >= 35 and data_science >= 35 and web_development >= 35

if all_passed:
    if average_marks >= 75:
        result = "Pass"
        grade = "Distinction"
    elif average_marks >= 60:
        result = "Pass"
        grade = "First Class"
    elif average_marks >= 50:
        result = "Pass"
        grade = "Second Class"
    else:
        result = "Pass"
        grade = "Pass"
else:
    result = "Fail"
    grade = "Fail"

print("\nStudent personal information: \n")
print(f"Full Name: {name}")
print(f"Age: {age}")
print(f"Mobile Number: {mobile_number}")
print(f"Email Id: {email_id}")
print(f"Department: {department}")
print(f"Roll Number: {roll_number}")
print(f"City: {city}")

print("\nStudent Marks for 5 subjects: \n")
print(f"Python: {pythonmarks}, Java: {java}, Database: {database}, Data Science: {data_science}, Web Development: {web_development}")
print(f"Total Marks: {total_marks}, Average Marks: {average_marks:.2f}, Result: {result}, Grade: {grade}")
