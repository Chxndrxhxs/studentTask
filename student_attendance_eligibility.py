def check_exam_eligibility():
    student_name = input("Enter Student Name: ")
    working_days = int(input("Enter Total Working Days: "))
    days_attended = int(input("Enter Number of Days Attended: "))

    attendance_percentage = (days_attended / working_days) * 100

    print(f"\nStudent Full Name: {student_name}")
    print(f"Total Working Days: {working_days}")
    print(f"Attended Days: {days_attended}")
    print(f"Attendance Percentage: {attendance_percentage:.2f} %")

    if attendance_percentage >= 75:
        print("Exam Eligibility: Eligible")
    elif attendance_percentage >= 60:
        print("Exam Eligibility: Permission Required")
        medical_cert = input("Whether a medical certificate is submitted: ")
        if medical_cert.lower() == "yes":
            print("Exam Eligibility: Eligible (Medical Certificate Submitted)")
        else:
            print("Exam Eligibility: Not Eligible (No Medical Certificate)")
    else:
        print("Exam Eligibility: The student is not eligible for exams under any condition.")

if __name__ == "__main__":
    check_exam_eligibility()
