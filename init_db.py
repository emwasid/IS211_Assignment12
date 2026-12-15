import sqlite3

def create_database():
    connection = sqlite3.connect('hw13.db')
    cursor = connection.cursor()


    schema_file = open('schema.sql', 'r')
    cursor.executescript(schema_file.read())
    schema_file.close()


    student_list = [
        ('John', 'Smith'),
        ('Mohammed', 'Wasid')
    ]

    quiz_list = [
        ('Python Basics', 5, '2015-02-05'),
        ('PPR Scoring', 10, '2026-09-15'),
        ('Waiver Wire Basics', 8, '2026-09-22')
    ]

    result_list = [
        (1, 1, 85),
        (2, 2, 95),
        (2, 3, 88)
    ]

    for s in student_list:
      cursor.execute('insert into students (first_name, last_name) values (?, ?)', s)
    for q in quiz_list:
        cursor.execute('insert into quizzes (subject, num_questions, quiz_date) values (?, ?, ?)', q)
    for r in result_list:
        cursor.execute('insert into results (student_id, quiz_id, score) values (?, ?,  ?)', r)


    #cursor.execute('select * from students')
    #print(cursor.fetchall())
    #cursor.execute('select * from quizzes')
    #print(cursor.fetchall())
    #cursor.execute('select * from results')
    #print(cursor.fetchall())

    connection.commit()
    connection.close()
    print('hw13.db is ready')

if __name__ == '__main__':
    create_database()