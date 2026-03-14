import sqlite3

conn = sqlite3.connect('student_result_system.db')
cursor = conn.cursor()

print("=== NEW STUDENTS ADDED ===")
cursor.execute('SELECT roll_number, name, course, branch FROM students WHERE roll_number IN ("EC002", "ME002", "CS003", "IT002", "EC003")')
new_students = cursor.fetchall()
for student in new_students:
    print(f"  - {student[0]}: {student[1]} ({student[2]}, {student[3]})")

print("\n=== SEMESTER 2 EXAMS ADDED ===")
cursor.execute('SELECT roll_number, student_name, course, semester, exam_name FROM exams WHERE semester = 2 LIMIT 5')
sem2_exams = cursor.fetchall()
for exam in sem2_exams:
    print(f"  - {exam[0]}: {exam[1]} - {exam[4]} (Semester {exam[3]})")

print("\n=== NEW RESULTS ADDED ===")
cursor.execute('SELECT roll_number, student_name, semester, exam_name, percentage, grade FROM results WHERE exam_id > 6 ORDER BY exam_id LIMIT 8')
new_results = cursor.fetchall()
for result in new_results:
    print(f"  - {result[0]}: {result[1]} - {result[3]} (Sem {result[2]}) - {result[4]}% ({result[5]})")

print("\n=== COURSE REPORTS ADDED ===")
cursor.execute('SELECT course, branch, semester, generated_at FROM course_reports ORDER BY course, branch, semester')
reports = cursor.fetchall()
for report in reports:
    print(f"  - {report[0]} ({report[1]}) - Semester {report[2]} - Generated: {report[3]}")

conn.close()
