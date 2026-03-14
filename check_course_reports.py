import sqlite3

conn = sqlite3.connect('student_result_system.db')
cursor = conn.cursor()

cursor.execute('PRAGMA table_info(course_reports)')
columns = cursor.fetchall()
print('Course reports table structure:')
for col in columns:
    print(f'  - {col[1]} ({col[2]})')

conn.close()
