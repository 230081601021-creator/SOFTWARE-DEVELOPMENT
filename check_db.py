import sqlite3

# Connect to the database
conn = sqlite3.connect('student_result_system.db')
cursor = conn.cursor()

# Check tables
cursor.execute('SELECT name FROM sqlite_master WHERE type="table"')
tables = cursor.fetchall()
print('Tables in database:')
for table in tables:
    print(f'  - {table[0]}')

# Check data counts
if 'students' in [t[0] for t in tables]:
    cursor.execute('SELECT COUNT(*) FROM students')
    print(f'\nStudents: {cursor.fetchone()[0]}')

if 'exams' in [t[0] for t in tables]:
    cursor.execute('SELECT COUNT(*) FROM exams')
    print(f'Exams: {cursor.fetchone()[0]}')

if 'results' in [t[0] for t in tables]:
    cursor.execute('SELECT COUNT(*) FROM results')
    print(f'Results: {cursor.fetchone()[0]}')

# Show sample data
if 'students' in [t[0] for t in tables]:
    cursor.execute('SELECT roll_number, name, course FROM students LIMIT 3')
    students = cursor.fetchall()
    print('\nSample students:')
    for student in students:
        print(f'  - {student[0]}: {student[1]}, {student[2]}')

conn.close()
