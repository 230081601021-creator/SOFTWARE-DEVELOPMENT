import sqlite3

conn = sqlite3.connect('student_result_system.db')
cursor = conn.cursor()

# Get table structure for students
cursor.execute('PRAGMA table_info(students)')
columns = cursor.fetchall()
print('Students table structure:')
for col in columns:
    print(f'  - {col[1]} ({col[2]})')

print('\nExams table structure:')
cursor.execute('PRAGMA table_info(exams)')
columns = cursor.fetchall()
for col in columns:
    print(f'  - {col[1]} ({col[2]})')

print('\nResults table structure:')
cursor.execute('PRAGMA table_info(results)')
columns = cursor.fetchall()
for col in columns:
    print(f'  - {col[1]} ({col[2]})')

conn.close()
