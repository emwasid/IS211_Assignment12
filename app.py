import sqlite3
from flask import Flask, render_template, request, redirect, session
app = Flask(__name__)

app.secret_key = 'is11 week 12 secret key'

def get_db():
    connection = sqlite3.connect('hw13.db')
    connection.row_factory = sqlite3.Row
    return connection

@app.route('/')
def home():
    return redirect('/dashboard')

@app.route('/login', methods=['GET', 'POST'])
def login():
    error = None
    if request.method == 'POST':
        #print(request.form)
        if request.form['username'] == 'admin' and request.form['password'] == 'password':
            session['logged_in'] = True
            return redirect('/dashboard')
        else:
            error = 'Wrong username or password. Please try again.'
    return render_template('login.html', error=error)

@app.route('/logout')
def logout():
    session['logged_in'] = False
    return redirect('/login')


@app.route('/dashboard')
def dashboard():
    if not session.get('logged_in'):
        return redirect('/login')

    connection = get_db()
    students = connection.execute('select * from students').fetchall()
    quizzes = connection.execute('select * from quizzes').fetchall()
    connection.close()
    return render_template('dashboard.html', students=students, quizzes=quizzes)

@app.route('/student/add', methods=['GET', 'POST'])
def add_student():
    if not session.get('logged_in'):
        return redirect('/login')

    error = None
    if request.method == 'POST':
        first_name = request.form['first_name']
        last_name = request.form['last_name']
        #print(f'First Name: {first_name}, Last Name: {last_name}')

        if first_name == "" or last_name == "":
            error = 'Please enter a first name and a last name.'
        else:
            connection = get_db()
            connection.execute('insert into students (first_name, last_name) values (?, ?)', (first_name, last_name))

            connection.commit()
            connection.close()

            return redirect('/dashboard')
    return render_template('add_student.html', error=error)

@app.route('/quiz/add', methods=['GET', 'POST'])
def add_quiz():
    if not session.get('logged_in'):
        return redirect('/login')

    error = None
    if request.method == 'POST':
        subject = request.form['subject']
        num_questions = request.form['num_questions']
        quiz_date = request.form['quiz_date']

        if subject == '' or not num_questions.isdigit()  or quiz_date == '':
            error = 'Please fill in every box. Whole Numbers only for num_questions'
        else:
            connection = get_db()
            connection.execute('insert into quizzes (subject, num_questions, quiz_date) values (?, ?, ?)', (subject, int(num_questions), quiz_date))

            connection.commit()
            connection.close()

            return redirect('/dashboard')

    return render_template('add_quiz.html', error=error)

@app.route('/student/<int:student_id>')
def student_results(student_id):
    if not session.get('logged_in'):
        return redirect('/login')

    connection = get_db()
    student = connection.execute('select * from students where id = ?', (student_id,)).fetchone()
    results = connection.execute('select * from results where student_id = ?', (student_id,)).fetchall()
    connection.close()

    #print(f'{len(results)} results found')

    #testing average d
    average = 0
    if len(results) > 0:
        total = 0
        for result in results:
            total = total + result['score']
        average = round(total / len(results), 1)



    return render_template('student_results.html', student=student, results=results, average=average)

@app.route('/results/add', methods=['GET', 'POST'])
def add_result():
    if not session.get('logged_in'):
        return redirect('/login')

    connection = get_db()
    error = None

    if request.method == 'POST':
        student_id = request.form['student_id']
        quiz_id = request.form['quiz_id']
        score = request.form['score']
        #print(f'Student ID: {student_id}, Quiz ID: {quiz_id}, Score: {score}')

        if not score.isdigit() or int(score) > 100:
            error = 'The score has to be a whole number from 0 to 100.'
        else:
            connection.execute('insert into results (student_id, quiz_id, score) values (?, ?, ?)', [student_id, quiz_id, int(score)])

            connection.commit()
            connection.close()

            return redirect('/dashboard')

    students = connection.execute('select * from students').fetchall()
    quizzes = connection.execute('select * from quizzes').fetchall()
    connection.close()

    return render_template('add_result.html', students=students, quizzes=quizzes, error=error)









if __name__ == '__main__':
    app.run(debug=True)