-- create tables

drop table if exists results;
drop table if exists students;
drop table if exists quizzes;

create table students (
    id integer primary key autoincrement,
    first_name varchar(255) not null,
    last_name varchar(255) not null
);

create table quizzes (
    id integer primary key autoincrement,
    subject varchar(255) not null,
    num_questions integer not null,
    quiz_date varchar(255) not null

);

create table results (
    id integer primary key autoincrement,
    student_id integer not null,
    quiz_id integer not null,
    score integer not null,
    foreign key (student_id) references students (id),
    foreign key (quiz_id) references quizzes (id)

);