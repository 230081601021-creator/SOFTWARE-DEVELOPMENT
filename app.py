from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import sqlite3
import json
from datetime import datetime
import os

app = Flask(__name__)
CORS(app)

# Database configuration
DATABASE = 'student_result_system.db'

def get_db():
    db = sqlite3.connect(DATABASE, timeout=30.0)
    db.row_factory = sqlite3.Row
    return db

def init_db():
    if not os.path.exists(DATABASE):
        with app.app_context():
            db = get_db()
            with app.open_resource('backend/init_db.sql', mode='r') as f:
                db.cursor().executescript(f.read())
            db.commit()

# Routes for serving HTML pages
@app.route('/')
def index():
    return render_template('dashboard.html')

@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

@app.route('/course')
def course():
    return render_template('course.html')

@app.route('/student')
def student():
    return render_template('student.html')

@app.route('/exam')
def exam():
    return render_template('exam.html')

@app.route('/result')
def result():
    return render_template('result.html')

@app.route('/final-report')
def final_report():
    return render_template('final-report.html')

@app.route('/course-report')
def course_report():
    return render_template('course-report.html')

# API Routes for Dashboard
@app.route('/api/dashboard/stats')
def get_dashboard_stats():
    db = get_db()
    try:
        # Get total students
        cursor = db.execute('SELECT COUNT(*) as count FROM students')
        total_students = cursor.fetchone()['count']
        
        # Get total courses
        cursor = db.execute('SELECT COUNT(*) as count FROM courses')
        total_courses = cursor.fetchone()['count']
        
        # Get total exams
        cursor = db.execute('SELECT COUNT(*) as count FROM exams')
        total_exams = cursor.fetchone()['count']
        
        # Calculate pass rate
        cursor = db.execute('SELECT COUNT(*) as count FROM results WHERE grade != "F"')
        passed = cursor.fetchone()['count']
        cursor = db.execute('SELECT COUNT(*) as count FROM results')
        total_results = cursor.fetchone()['count']
        pass_rate = (passed / total_results * 100) if total_results > 0 else 0
        
        return jsonify({
            'total_students': total_students,
            'total_courses': total_courses,
            'total_exams': total_exams,
            'pass_rate': round(pass_rate, 1)
        })
    finally:
        db.close()

@app.route('/api/dashboard/activities')
def get_dashboard_activities():
    # Return some sample activities
    activities = [
        {
            'date': datetime.now().strftime('%Y-%m-%d'),
            'activity': 'Student Registration',
            'details': 'New student added to the system'
        },
        {
            'date': datetime.now().strftime('%Y-%m-%d'),
            'activity': 'Result Entry',
            'details': 'Exam results updated'
        }
    ]
    return jsonify(activities)

# API Routes for Courses
@app.route('/api/courses', methods=['GET'])
def get_courses():
    db = get_db()
    cursor = db.execute('SELECT * FROM courses ORDER BY name')
    courses = [dict(row) for row in cursor.fetchall()]
    return jsonify(courses)

@app.route('/api/courses', methods=['POST'])
def create_course():
    data = request.get_json()
    try:
        db = get_db()
        cursor = db.execute(
            'INSERT INTO courses (name, duration, branch, description) VALUES (?, ?, ?, ?)',
            (data['name'], data['duration'], data['branch'], data.get('description', ''))
        )
        db.commit()
        return jsonify({'success': True, 'id': cursor.lastrowid})
    except sqlite3.IntegrityError as e:
        if 'UNIQUE constraint failed: courses.name' in str(e):
            return jsonify({'error': 'Course name already exists. Please use a different name.'}), 400
        return jsonify({'error': 'Database constraint violation.'}), 400
    except Exception as e:
        return jsonify({'error': f'Failed to create course: {str(e)}'}), 500

@app.route('/api/courses/<int:course_id>', methods=['GET'])
def get_course(course_id):
    db = get_db()
    cursor = db.execute('SELECT * FROM courses WHERE id = ?', (course_id,))
    course = cursor.fetchone()
    if course:
        return jsonify(dict(course))
    return jsonify({'error': 'Course not found'}), 404

@app.route('/api/courses/<int:course_id>', methods=['PUT'])
def update_course(course_id):
    data = request.get_json()
    db = get_db()
    cursor = db.execute(
        'UPDATE courses SET name = ?, duration = ?, branch = ?, description = ? WHERE id = ?',
        (data['name'], data['duration'], data['branch'], data.get('description', ''), course_id)
    )
    db.commit()
    return jsonify({'success': True})

@app.route('/api/courses/<int:course_id>', methods=['DELETE'])
def delete_course(course_id):
    db = get_db()
    cursor = db.execute('DELETE FROM courses WHERE id = ?', (course_id,))
    db.commit()
    return jsonify({'success': True})

# API Routes for Students
@app.route('/api/students', methods=['GET'])
def get_students():
    db = get_db()
    cursor = db.execute('SELECT * FROM students ORDER BY name')
    students = [dict(row) for row in cursor.fetchall()]
    return jsonify(students)

@app.route('/api/students', methods=['POST'])
def create_student():
    data = request.get_json()
    db = get_db()
    cursor = db.execute(
        '''INSERT INTO students 
        (roll_number, name, email, gender, dob, contact, address, mother_name, father_name, admission_date, course, branch) 
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)''',
        (data['roll_number'], data['name'], data['email'], data['gender'], data['dob'], 
         data['contact'], data['address'], data['mother_name'], data['father_name'], 
         data['admission_date'], data['course'], data['branch'])
    )
    db.commit()
    return jsonify({'success': True, 'id': cursor.lastrowid})

@app.route('/api/students/<int:student_id>', methods=['GET'])
def get_student(student_id):
    db = get_db()
    cursor = db.execute('SELECT * FROM students WHERE id = ?', (student_id,))
    student = cursor.fetchone()
    if student:
        return jsonify(dict(student))
    return jsonify({'error': 'Student not found'}), 404

@app.route('/api/students/roll/<roll_number>', methods=['GET'])
def get_student_by_roll(roll_number):
    try:
        db = get_db()
        cursor = db.execute('SELECT * FROM students WHERE roll_number = ?', (roll_number,))
        student = cursor.fetchone()
        if student:
            return jsonify(dict(student))
        return jsonify({'error': 'Student not found'}), 404
    except Exception as e:
        return jsonify({'error': f'Failed to load student: {str(e)}'}), 500

@app.route('/api/students/<int:student_id>', methods=['PUT'])
def update_student(student_id):
    data = request.get_json()
    db = get_db()
    cursor = db.execute(
        '''UPDATE students SET 
        roll_number = ?, name = ?, email = ?, gender = ?, dob = ?, contact = ?, 
        address = ?, mother_name = ?, father_name = ?, admission_date = ?, course = ?, branch = ? 
        WHERE id = ?''',
        (data['roll_number'], data['name'], data['email'], data['gender'], data['dob'], 
         data['contact'], data['address'], data['mother_name'], data['father_name'], 
         data['admission_date'], data['course'], data['branch'], student_id)
    )
    db.commit()
    return jsonify({'success': True})

@app.route('/api/students/<int:student_id>', methods=['DELETE'])
def delete_student(student_id):
    db = get_db()
    cursor = db.execute('DELETE FROM students WHERE id = ?', (student_id,))
    db.commit()
    return jsonify({'success': True})

# API Routes for Exams
@app.route('/api/exams', methods=['GET'])
def get_exams():
    db = get_db()
    cursor = db.execute('SELECT * FROM exams ORDER BY created_at DESC')
    exams = [dict(row) for row in cursor.fetchall()]
    return jsonify(exams)

@app.route('/api/exams', methods=['POST'])
def create_exam():
    data = request.get_json()
    try:
        db = get_db()
        cursor = db.execute(
            '''INSERT INTO exams 
            (roll_number, student_name, course, semester, exam_name, subject1, subject2, subject3, subject4, subject5, subject6) 
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)''',
            (data['roll_number'], data['student_name'], data['course'], data['semester'], data['exam_name'],
             data.get('subject1'), data.get('subject2'), data.get('subject3'), data.get('subject4'), data.get('subject5'), data.get('subject6'))
        )
        db.commit()
        return jsonify({'success': True, 'id': cursor.lastrowid})
    except sqlite3.IntegrityError as e:
        if 'UNIQUE constraint failed' in str(e):
            return jsonify({'error': 'Exam with this name already exists for this student.'}), 400
        return jsonify({'error': 'Database constraint violation.'}), 400
    except KeyError as e:
        return jsonify({'error': f'Missing required field: {str(e)}'}), 400
    except Exception as e:
        return jsonify({'error': f'Failed to create exam: {str(e)}'}), 500

@app.route('/api/exams/<int:exam_id>', methods=['GET'])
def get_exam(exam_id):
    try:
        db = get_db()
        cursor = db.execute('SELECT * FROM exams WHERE id = ?', (exam_id,))
        exam = cursor.fetchone()
        if exam:
            return jsonify(dict(exam))
        return jsonify({'error': 'Exam not found'}), 404
    except Exception as e:
        return jsonify({'error': f'Failed to load exam: {str(e)}'}), 500

@app.route('/api/exams/student/<roll_number>', methods=['GET'])
def get_exams_by_student(roll_number):
    try:
        db = get_db()
        cursor = db.execute('SELECT * FROM exams WHERE roll_number = ? ORDER BY semester', (roll_number,))
        exams = [dict(row) for row in cursor.fetchall()]
        return jsonify(exams)
    except Exception as e:
        return jsonify({'error': f'Failed to load exams: {str(e)}'}), 500

@app.route('/api/exams/<roll_number>/<semester>', methods=['GET'])
def get_exams_by_student_semester(roll_number, semester):
    try:
        db = get_db()
        cursor = db.execute(
            'SELECT * FROM exams WHERE roll_number = ? AND semester = ? ORDER BY created_at DESC', 
            (roll_number, semester)
        )
        exams = [dict(row) for row in cursor.fetchall()]
        return jsonify(exams)
    except Exception as e:
        return jsonify({'error': f'Failed to load exams: {str(e)}'}), 500

@app.route('/api/exams/<int:exam_id>', methods=['PUT'])
def update_exam(exam_id):
    data = request.get_json()
    db = get_db()
    cursor = db.execute(
        '''UPDATE exams SET 
        roll_number = ?, student_name = ?, course = ?, semester = ?, exam_name = ?, 
        subject1 = ?, subject2 = ?, subject3 = ?, subject4 = ?, subject5 = ?, subject6 = ? 
        WHERE id = ?''',
        (data['roll_number'], data['student_name'], data['course'], data['semester'], data['exam_name'],
         data.get('subject1'), data.get('subject2'), data.get('subject3'), data.get('subject4'), data.get('subject5'), data.get('subject6'), exam_id)
    )
    db.commit()
    return jsonify({'success': True})

@app.route('/api/exams/<int:exam_id>', methods=['DELETE'])
def delete_exam(exam_id):
    db = get_db()
    cursor = db.execute('DELETE FROM exams WHERE id = ?', (exam_id,))
    db.commit()
    return jsonify({'success': True})

# API Routes for Results
@app.route('/api/results', methods=['GET'])
def get_results():
    db = get_db()
    cursor = db.execute('SELECT * FROM results ORDER BY created_at DESC')
    results = [dict(row) for row in cursor.fetchall()]
    # Parse marks JSON
    for result in results:
        if result['marks']:
            result['marks'] = json.loads(result['marks'])
    return jsonify(results)

@app.route('/api/results', methods=['POST'])
def create_result():
    data = request.get_json()
    try:
        db = get_db()
        cursor = db.execute(
            '''INSERT INTO results 
            (roll_number, student_name, course, branch, semester, exam_id, exam_name, marks, total_marks, obtained_marks, percentage, grade) 
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)''',
            (data['roll_number'], data['student_name'], data['course'], data['branch'], data['semester'], 
             data['exam_id'], data['exam_name'], json.dumps(data['marks']), 
             data['total_marks'], data['obtained_marks'], data['percentage'], data['grade'])
        )
        db.commit()
        return jsonify({'success': True, 'id': cursor.lastrowid})
    except sqlite3.IntegrityError as e:
        if 'UNIQUE constraint failed' in str(e):
            return jsonify({'error': 'Result for this student, semester, and exam already exists.'}), 400
        return jsonify({'error': 'Database constraint violation.'}), 400
    except KeyError as e:
        return jsonify({'error': f'Missing required field: {str(e)}'}), 400
    except Exception as e:
        return jsonify({'error': f'Failed to create result: {str(e)}'}), 500

@app.route('/api/results/<int:result_id>', methods=['GET'])
def get_result(result_id):
    db = get_db()
    cursor = db.execute('SELECT * FROM results WHERE id = ?', (result_id,))
    result = cursor.fetchone()
    if result:
        result_dict = dict(result)
        if result_dict['marks']:
            result_dict['marks'] = json.loads(result_dict['marks'])
        return jsonify(result_dict)
    return jsonify({'error': 'Result not found'}), 404

@app.route('/api/results/student/<roll_number>', methods=['GET'])
def get_results_by_student(roll_number):
    db = get_db()
    cursor = db.execute('SELECT * FROM results WHERE roll_number = ? ORDER BY semester, created_at', (roll_number,))
    results = [dict(row) for row in cursor.fetchall()]
    # Parse marks JSON
    for result in results:
        if result['marks']:
            result['marks'] = json.loads(result['marks'])
    return jsonify(results)

@app.route('/api/results/student/<roll_number>/semester/<semester>', methods=['GET'])
def get_results_by_student_semester(roll_number, semester):
    db = get_db()
    cursor = db.execute(
        'SELECT * FROM results WHERE roll_number = ? AND semester = ? ORDER BY created_at DESC', 
        (roll_number, semester)
    )
    results = [dict(row) for row in cursor.fetchall()]
    # Parse marks JSON
    for result in results:
        if result['marks']:
            result['marks'] = json.loads(result['marks'])
    return jsonify(results)

@app.route('/api/results/course/<course>/branch/<branch>', methods=['GET'])
def get_results_by_course_branch(course, branch):
    try:
        db = get_db()
        semester = request.args.get('semester')
        if semester:
            cursor = db.execute(
                'SELECT * FROM results WHERE course = ? AND branch = ? AND semester = ? ORDER BY semester, roll_number', 
                (course, branch, semester)
            )
        else:
            cursor = db.execute(
                'SELECT * FROM results WHERE course = ? AND branch = ? ORDER BY semester, roll_number', 
                (course, branch)
            )
        
        results = [dict(row) for row in cursor.fetchall()]
        return jsonify(results)
    except Exception as e:
        print(f"Error in get_results_by_course_branch: {str(e)}")
        return jsonify({"error": "Failed to fetch results"}), 500

@app.route('/api/results/<int:result_id>', methods=['PUT'])
def update_result(result_id):
    data = request.get_json()
    db = get_db()
    cursor = db.execute(
        '''UPDATE results SET 
        roll_number = ?, student_name = ?, course = ?, semester = ?, exam_id = ?, exam_name = ?, 
        marks = ?, total_marks = ?, obtained_marks = ?, percentage = ?, grade = ? 
        WHERE id = ?''',
        (data['roll_number'], data['student_name'], data['course'], data['semester'], 
         data['exam_id'], data['exam_name'], json.dumps(data['marks']), 
         data['total_marks'], data['obtained_marks'], data['percentage'], data['grade'], result_id)
    )
    db.commit()
    return jsonify({'success': True})

@app.route('/api/results/<int:result_id>', methods=['DELETE'])
def delete_result(result_id):
    db = get_db()
    cursor = db.execute('DELETE FROM results WHERE id = ?', (result_id,))
    db.commit()
    return jsonify({'success': True})

# API Routes for Chatbot
@app.route('/api/chatbot', methods=['POST'])
def chatbot_response():
    data = request.get_json()
    message = data.get('message', '').lower()
    
    # Simple keyword-based responses
    responses = {
        'hello': 'Hello! How can I help you with the Student Result Management System?',
        'hi': 'Hi there! What can I assist you with today?',
        'help': 'I can help you with managing courses, students, exams, and results. What do you need help with?',
        'course': 'You can manage courses from the "Manage Course Details" page. You can add, update, and delete courses there.',
        'student': 'Student management is available in the "Manage Student Details" section. You can add new students and update their information.',
        'exam': 'Exam details can be managed from the "Student Exam Details" page. You can schedule exams and assign subjects.',
        'result': 'Results can be added and managed from the "Add Result Details" page. You can enter marks and calculate percentages.',
        'report': 'You can generate reports from the "Final Report Details" and "Course Report Details" pages.',
        'grade': 'Grades are calculated as follows: A+ (90-100%), A (80-89%), B+ (70-79%), B (60-69%), C+ (50-59%), C (40-49%), F (below 40%)',
        'pass': 'The passing grade is C (40% and above). Students scoring below 40% are marked as failed.',
        'dashboard': 'The dashboard shows overall statistics including total students, courses, exams, and pass rate.',
        'search': 'You can search for students, courses, and results using the search bars on each page.',
        'export': 'You can export reports from the Course Report page using the "Export Report" button.',
        'print': 'Use the "Print Report" button to print reports in a printer-friendly format.',
        'delete': 'Be careful when deleting records as this action cannot be undone.',
        'save': 'Always save your data regularly to avoid losing information.',
        'error': 'If you encounter an error, try refreshing the page and checking your internet connection.',
        'login': 'This system currently doesn\'t require login for demo purposes.',
        'admin': 'This is the admin interface for managing the student result system.',
        'data': 'All data is stored locally in a SQLite database for this demo.',
        'backup': 'Remember to backup your database regularly to prevent data loss.',
        'default': 'I\'m not sure how to help with that. Please try asking about courses, students, exams, results, or reports.'
    }
    
    # Find the best matching response
    response = responses.get('default')
    for keyword in responses:
        if keyword in message:
            response = responses[keyword]
            break
    
    return jsonify({'response': response})

if __name__ == '__main__':
    init_db()
    app.run(debug=True, host='0.0.0.0', port=5000)
