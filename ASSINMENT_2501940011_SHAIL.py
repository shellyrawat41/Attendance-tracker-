# -------------------------------------------------------------
# Name: SHAIL RAWAT
# Date: 12-Nov-2025
# Roll no.: 2501940011
# Assignment Title: Attendance Tracker - Assignment 01
# Course: Programming for Problem Solving Using Python (ETCCPP171)
# -------------------------------------------------------------

from datetime import datetime

print("\n--- Attendance Management System ---")
print("Keep track of students who are present in class.\n")

records = {}

try:
    count = int(input("Enter how many students are present: "))
    for i in range(count):
        print(f"\nStudent {i + 1}")
        while True:
            s_name = input("Name: ").strip()
            if s_name == "":
                print("Name can't be empty. Try again.")
                continue
            if s_name in records:
                print("This student is already marked present.")
                continue
            break

        s_time = input("Enter check-in time (HH:MM AM/PM): ").strip()
        if s_time == "":
            s_time = datetime.now().strftime("%I:%M %p")

        records[s_name] = s_time

except ValueError:
    print("\nInvalid entry! Please enter numbers only.\n")

print("\n" + "=" * 45)
print(f"{'Student Name':20s} | {'Time In'}")
print("=" * 45)

for s_name, s_time in records.items():
    print(f"{s_name:20s} | {s_time}")

print("=" * 45)
print(f"Total Present: {len(records)}")

ask_absent = input("\nDo you want to check absentees? (y/n): ").lower()
if ask_absent == "y":
    try:
        total = int(input("Total number of students in class: "))
        absent = total - len(records)
        if absent < 0:
            absent = 0
        print(f"Total Absent: {absent}")
    except ValueError:
        print("Please enter a valid number.")

save_file = input("\nDo you want to save this report? (y/n): ").lower()
if save_file == "y":
    file = "attendance_data.txt"
    with open(file, "w") as f:
        f.write("Class Attendance Sheet\n")
        f.write(f"Date: {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}\n\n")
        f.write(f"{'Student Name':20s} | {'Time In'}\n")
        f.write("-" * 40 + "\n")
        for s_name, s_time in records.items():
            f.write(f"{s_name:20s} | {s_time}\n")
        f.write("-" * 40 + "\n")
        f.write(f"Total Present: {len(records)}\n")
        if 'absent' in locals():
            f.write(f"Total Absent: {absent}\n")
    print(f"\nData saved successfully in '{file}'.")

print("\nAttendance process completed.\n")
