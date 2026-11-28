total_days = int(input("Enter the total number of working days: "))
attendance = int(input("Enter the number of days you attended: "))
attendance_percentage = (attendance / total_days) * 100
print(f"Your attendance percentage is: {attendance_percentage:.2f}%")