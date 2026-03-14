import sqlite3
import json
from datetime import datetime

def add_sample_data():
    conn = sqlite3.connect('student_result_system.db')
    cursor = conn.cursor()
    
    # Additional students
    new_students = [
        ('EC002', 'Emily Davis', 'emily.davis@email.com', 'Female', '2002-09-15', '9876543215', '789 Oak Ave, City', 'Jennifer Davis', 'Robert Davis', '2020-07-01', 'Electronics and Communication', 'Electronics'),
        ('ME002', 'David Wilson', 'david.wilson@email.com', 'Male', '2002-04-22', '9876543216', '321 Pine St, City', 'Susan Wilson', 'William Wilson', '2020-07-01', 'Mechanical Engineering', 'Mechanical'),
        ('CS003', 'Alex Turner', 'alex.turner@email.com', 'Male', '2002-07-10', '9876543217', '456 Cedar Ln, City', 'Maria Turner', 'Charles Turner', '2020-07-01', 'Computer Science Engineering', 'Computer Science'),
        ('IT002', 'Sophie Martin', 'sophie.martin@email.com', 'Female', '2002-12-05', '9876543218', '654 Birch Rd, City', 'Lisa Martin', 'Paul Martin', '2020-07-01', 'Information Technology', 'Information Technology'),
        ('EC003', 'Ryan Garcia', 'ryan.garcia@email.com', 'Male', '2002-03-18', '9876543219', '987 Spruce Way, City', 'Anna Garcia', 'Carlos Garcia', '2020-07-01', 'Electronics and Communication', 'Electronics'),
    ]
    
    # Insert new students
    cursor.executemany('''INSERT OR IGNORE INTO students 
        (roll_number, name, email, gender, dob, contact, address, mother_name, father_name, admission_date, course, branch) 
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)''', new_students)
    
    # Additional exams for semester 2
    new_exams = [
        ('CS001', 'John Doe', 'Computer Science Engineering', 2, 'Mid Term Exam', 'Mathematics II', 'Data Structures', 'Digital Logic', 'Computer Organization', 'Database Systems', 'Software Engineering'),
        ('CS001', 'John Doe', 'Computer Science Engineering', 2, 'Final Exam', 'Mathematics II', 'Data Structures', 'Digital Logic', 'Computer Organization', 'Database Systems', 'Software Engineering'),
        ('CS002', 'Jane Smith', 'Computer Science Engineering', 2, 'Mid Term Exam', 'Mathematics II', 'Data Structures', 'Digital Logic', 'Computer Organization', 'Database Systems', 'Software Engineering'),
        ('CS002', 'Jane Smith', 'Computer Science Engineering', 2, 'Final Exam', 'Mathematics II', 'Data Structures', 'Digital Logic', 'Computer Organization', 'Database Systems', 'Software Engineering'),
        ('EC001', 'Sarah Williams', 'Electronics and Communication', 2, 'Mid Term Exam', 'Mathematics II', 'Analog Circuits', 'Digital Circuits', 'Signals and Systems', 'Electromagnetic Theory', 'Communication Systems'),
        ('EC001', 'Sarah Williams', 'Electronics and Communication', 2, 'Final Exam', 'Mathematics II', 'Analog Circuits', 'Digital Circuits', 'Signals and Systems', 'Electromagnetic Theory', 'Communication Systems'),
        ('ME001', 'Tom Brown', 'Mechanical Engineering', 2, 'Mid Term Exam', 'Mathematics II', 'Thermodynamics', 'Fluid Mechanics', 'Material Science', 'Machine Design', 'Manufacturing Processes'),
        ('ME001', 'Tom Brown', 'Mechanical Engineering', 2, 'Final Exam', 'Mathematics II', 'Thermodynamics', 'Fluid Mechanics', 'Material Science', 'Machine Design', 'Manufacturing Processes'),
    ]
    
    # Insert new exams
    cursor.executemany('''INSERT OR IGNORE INTO exams 
        (roll_number, student_name, course, semester, exam_name, subject1, subject2, subject3, subject4, subject5, subject6) 
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)''', new_exams)
    
    # Additional results with varied performance
    new_results = [
        # John Doe - Semester 2 results (improved performance)
        ('CS001', 'John Doe', 'Computer Science Engineering', 'Computer Science', 2, 7, 'Mid Term Exam', 
         '{"Mathematics II": 90, "Data Structures": 85, "Digital Logic": 88, "Computer Organization": 92, "Database Systems": 87, "Software Engineering": 91}', 600, 533, 88.8, 'A+'),
        ('CS001', 'John Doe', 'Computer Science Engineering', 'Computer Science', 2, 8, 'Final Exam', 
         '{"Mathematics II": 93, "Data Structures": 89, "Digital Logic": 91, "Computer Organization": 94, "Database Systems": 90, "Software Engineering": 95}', 600, 552, 92.0, 'A+'),
        
        # Jane Smith - Semester 2 results (consistent high performance)
        ('CS002', 'Jane Smith', 'Computer Science Engineering', 'Computer Science', 2, 9, 'Mid Term Exam', 
         '{"Mathematics II": 96, "Data Structures": 94, "Digital Logic": 95, "Computer Organization": 97, "Database Systems": 93, "Software Engineering": 98}', 600, 573, 95.5, 'A+'),
        ('CS002', 'Jane Smith', 'Computer Science Engineering', 'Computer Science', 2, 10, 'Final Exam', 
         '{"Mathematics II": 98, "Data Structures": 96, "Digital Logic": 97, "Computer Organization": 99, "Database Systems": 95, "Software Engineering": 97}', 600, 582, 97.0, 'A+'),
        
        # Sarah Williams - Semester 2 results (good performance)
        ('EC001', 'Sarah Williams', 'Electronics and Communication', 'Electronics', 2, 11, 'Mid Term Exam', 
         '{"Mathematics II": 85, "Analog Circuits": 82, "Digital Circuits": 88, "Signals and Systems": 84, "Electromagnetic Theory": 80, "Communication Systems": 86}', 600, 505, 84.2, 'A'),
        ('EC001', 'Sarah Williams', 'Electronics and Communication', 'Electronics', 2, 12, 'Final Exam', 
         '{"Mathematics II": 88, "Analog Circuits": 85, "Digital Circuits": 91, "Signals and Systems": 87, "Electromagnetic Theory": 83, "Communication Systems": 89}', 600, 523, 87.2, 'A+'),
        
        # Tom Brown - Semester 2 results (average performance)
        ('ME001', 'Tom Brown', 'Mechanical Engineering', 'Mechanical', 2, 13, 'Mid Term Exam', 
         '{"Mathematics II": 75, "Thermodynamics": 72, "Fluid Mechanics": 78, "Material Science": 74, "Machine Design": 76, "Manufacturing Processes": 73}', 600, 448, 74.7, 'B+'),
        ('ME001', 'Tom Brown', 'Mechanical Engineering', 'Mechanical', 2, 14, 'Final Exam', 
         '{"Mathematics II": 78, "Thermodynamics": 75, "Fluid Mechanics": 80, "Material Science": 77, "Machine Design": 79, "Manufacturing Processes": 76}', 600, 465, 77.5, 'B+'),
        
        # New students - Semester 1 results
        ('EC002', 'Emily Davis', 'Electronics and Communication', 'Electronics', 1, 15, 'Mid Term Exam', 
         '{"Mathematics I": 88, "Physics I": 85, "Chemistry I": 90, "Programming Fundamentals": 87, "English Communication": 92, "Engineering Graphics": 84}', 600, 526, 87.7, 'A+'),
        ('ME002', 'David Wilson', 'Mechanical Engineering', 'Mechanical', 1, 16, 'Mid Term Exam', 
         '{"Mathematics I": 82, "Physics I": 79, "Chemistry I": 85, "Programming Fundamentals": 78, "English Communication": 83, "Engineering Graphics": 77}', 600, 484, 80.7, 'A'),
        ('CS003', 'Alex Turner', 'Computer Science Engineering', 'Computer Science', 1, 17, 'Mid Term Exam', 
         '{"Mathematics I": 91, "Physics I": 88, "Chemistry I": 86, "Programming Fundamentals": 93, "English Communication": 89, "Engineering Graphics": 85}', 600, 532, 88.7, 'A+'),
        ('IT002', 'Sophie Martin', 'Information Technology', 'Information Technology', 1, 18, 'Mid Term Exam', 
         '{"Mathematics I": 86, "Physics I": 83, "Chemistry I": 88, "Programming Fundamentals": 90, "English Communication": 91, "Engineering Graphics": 82}', 600, 520, 86.7, 'A+'),
        ('EC003', 'Ryan Garcia', 'Electronics and Communication', 'Electronics', 1, 19, 'Mid Term Exam', 
         '{"Mathematics I": 79, "Physics I": 76, "Chemistry I": 82, "Programming Fundamentals": 80, "English Communication": 85, "Engineering Graphics": 74}', 600, 476, 79.3, 'B+'),
    ]
    
    # Insert new results
    cursor.executemany('''INSERT OR IGNORE INTO results 
        (roll_number, student_name, course, branch, semester, exam_id, exam_name, marks, total_marks, obtained_marks, percentage, grade) 
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)''', new_results)
    
    # Add some course reports with JSON report_data
    course_reports = [
        ('Computer Science Engineering', 'Computer Science', 1, '{"total_students": 3, "passed_students": 3, "failed_students": 0, "average_percentage": 85.5, "pass_rate": 100.0, "grade_distribution": {"A+": 2, "A": 1, "B+": 0, "B": 0, "C+": 0, "C": 0, "F": 0}}', '2024-01-15'),
        ('Computer Science Engineering', 'Computer Science', 2, '{"total_students": 2, "passed_students": 2, "failed_students": 0, "average_percentage": 93.2, "pass_rate": 100.0, "grade_distribution": {"A+": 2, "A": 0, "B+": 0, "B": 0, "C+": 0, "C": 0, "F": 0}}', '2024-06-15'),
        ('Electronics and Communication', 'Electronics', 1, '{"total_students": 2, "passed_students": 2, "failed_students": 0, "average_percentage": 86.0, "pass_rate": 100.0, "grade_distribution": {"A+": 1, "A": 1, "B+": 0, "B": 0, "C+": 0, "C": 0, "F": 0}}', '2024-01-15'),
        ('Electronics and Communication', 'Electronics', 2, '{"total_students": 1, "passed_students": 1, "failed_students": 0, "average_percentage": 85.9, "pass_rate": 100.0, "grade_distribution": {"A+": 1, "A": 0, "B+": 0, "B": 0, "C+": 0, "C": 0, "F": 0}}', '2024-06-15'),
        ('Mechanical Engineering', 'Mechanical', 1, '{"total_students": 1, "passed_students": 1, "failed_students": 0, "average_percentage": 76.2, "pass_rate": 100.0, "grade_distribution": {"A+": 0, "A": 0, "B+": 1, "B": 0, "C+": 0, "C": 0, "F": 0}}', '2024-01-15'),
        ('Mechanical Engineering', 'Mechanical', 2, '{"total_students": 1, "passed_students": 1, "failed_students": 0, "average_percentage": 76.1, "pass_rate": 100.0, "grade_distribution": {"A+": 0, "A": 0, "B+": 1, "B": 0, "C+": 0, "C": 0, "F": 0}}', '2024-06-15'),
        ('Information Technology', 'Information Technology', 1, '{"total_students": 2, "passed_students": 2, "failed_students": 0, "average_percentage": 81.5, "pass_rate": 100.0, "grade_distribution": {"A+": 1, "A": 0, "B+": 1, "B": 0, "C+": 0, "C": 0, "F": 0}}', '2024-01-15'),
    ]
    
    cursor.executemany('''INSERT OR IGNORE INTO course_reports 
        (course, branch, semester, report_data, generated_at) 
        VALUES (?, ?, ?, ?, ?)''', course_reports)
    
    # Commit changes
    conn.commit()
    
    # Print summary
    cursor.execute('SELECT COUNT(*) FROM students')
    student_count = cursor.fetchone()[0]
    
    cursor.execute('SELECT COUNT(*) FROM exams')
    exam_count = cursor.fetchone()[0]
    
    cursor.execute('SELECT COUNT(*) FROM results')
    result_count = cursor.fetchone()[0]
    
    cursor.execute('SELECT COUNT(*) FROM course_reports')
    report_count = cursor.fetchone()[0]
    
    print(f"Successfully added sample data:")
    print(f"  - Total students: {student_count}")
    print(f"  - Total exams: {exam_count}")
    print(f"  - Total results: {result_count}")
    print(f"  - Total course reports: {report_count}")
    
    conn.close()

if __name__ == "__main__":
    add_sample_data()
