total_days = int(input("Enter the total number of working days: "))
attendance = int(input("Enter the number of days you attended: "))
attendance_percentage = (attendance / total_days) * 100
print(f"Your attendance percentage is: {attendance_percentage:.2f}%")
attendance_marks = 0
if attendance_percentage >= 96 and attendance_percentage <= 100:
    attendance_marks = 5
elif attendance_percentage >= 91 and attendance_percentage < 96:
    attendance_marks = 4
elif attendance_percentage >= 86 and attendance_percentage < 91:
    attendance_marks = 3
elif attendance_percentage >= 81 and attendance_percentage < 86:
    attendance_marks = 2
else:
    attendance_marks = 0 

print(f"Your attendance marks are: {attendance_marks}")