Attendance Tracker

Author: Shail Rawat
Roll No.: 2501940011
Course: MCA (AI/ML)
Faculty: Ms. Neha Kaushik
Assignment Title: Attendance Tracker

 Project Overview

The Attendance Tracker is a Python-based terminal application for managing daily classroom attendance.
It enables teachers to mark students present, record their check-in times (automatically or manually), calculate absentees, and export attendance logs to text or CSV files.

It is designed to demonstrate data validation, file handling, and user interaction logic — all implemented in Python for practical coursework.

 Features

Add or bulk-record student attendance

Auto or manual time logging

Edit, delete, and search records

Prevent duplicate or blank entries

Calculate absentees based on class strength

View formatted attendance summaries

Save data to .txt or .csv files for future use

 Attendance Report — Session 1

File: attendance_log.txt
Date: 13-11-2025 17:57:23

No.	Student Name	Check-in Time
1	Gaurav	10:12
2	Shail	10:11
3	SK	09:45
4	Arshit	05:45
5	Aadi	06:45
6	Rahul	09:50
7	Ravi	06:55
8	Neha	07:15
9	Pankaj	06:40
10	Saksham	03:45

Total Present: 10
Total Absent: 5

 Attendance Report — Session 2

File: attendance_data.txt
Date: 13-11-2025 18:13:22

No.	Student Name	Check-in Time
1	Aditya	12:15
2	SK Imam	12:16
3	Arshit Verma	12:18
4	Gaurav Kumar	12:17
5	Naina Kaushik	12:19
6	Shelly Rawat	12:20
7	Ravi Kumar	12:22
8	Diya	12:13
9	Yash	12:11
10	Yashika	12:21

Total Present: 10
Total Absent: 10

 Example Program Interaction
Step 1 — User adds student entries
Enter number of students to record: 10
Enter student name: Aditya
Enter check-in time (press Enter for current time): 12:15
...

Step 2 — Attendance Summary
Attendance Summary
----------------------------------------
Student Name        Time In
----------------------------------------
Aditya              12:15
SK Imam             12:16
Arshit Verma        12:18
Gaurav Kumar        12:17
...
----------------------------------------
Total Present: 10

Step 3 — Absentee Calculation
Do you want to calculate absentees? (yes/no): yes
Enter total number of students: 20
Total Present: 10
Total Absent : 10

Step 4 — Save Attendance
Do you want to save this record? (yes/no): yes
Data saved successfully in 'attendance_data.txt'.

 Files Included
File	Description
attendance_tracker.py	Main Python program
attendance_log.txt	Attendance report for Session 1
attendance_data.txt	Attendance report for Session 2
ReadMe.md	Project documentation