import sqlite3
import random
from faker import Faker
from datetime import datetime, timedelta

fake = Faker('uk_UA') 
conn = sqlite3.connect('university.db')
cursor = conn.cursor()
cursor.executescript('''
DROP TABLE IF EXISTS grades;
DROP TABLE IF EXISTS subjects;
DROP TABLE IF EXISTS students;
DROP TABLE IF EXISTS teachers;
DROP TABLE IF EXISTS groups;

CREATE TABLE groups (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL
);

CREATE TABLE teachers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL
);

CREATE TABLE subjects (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    teacher_id INTEGER,
    FOREIGN KEY (teacher_id) REFERENCES teachers (id)
);

CREATE TABLE students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    group_id INTEGER,
    FOREIGN KEY (group_id) REFERENCES groups (id)
);

CREATE TABLE grades (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER,
    subject_id INTEGER,
    grade INTEGER,
    date_received DATE,
    FOREIGN KEY (student_id) REFERENCES students (id),
    FOREIGN KEY (subject_id) REFERENCES subjects (id)
);
''')
groups = ['Група А', 'Група Б', 'Група В']
for group in groups:
    cursor.execute('INSERT INTO groups (name) VALUES (?)', (group,))

for _ in range(5):
    cursor.execute('INSERT INTO teachers (name) VALUES (?)', (fake.name(),))

subjects = ['Математика', 'Фізика', 'Історія', 'Мережі', 'Бази даних', 'Англійська', 'Філософія', 'Економіка']
for subject in subjects:
    teacher_id = random.randint(1, 5) 
    cursor.execute('INSERT INTO subjects (name, teacher_id) VALUES (?, ?)', (subject, teacher_id))

for _ in range(40):
    group_id = random.randint(1, 3) 
    cursor.execute('INSERT INTO students (name, group_id) VALUES (?, ?)', (fake.name(), group_id))

for student_id in range(1, 41):
    for _ in range(random.randint(15, 20)): 
        subject_id = random.randint(1, 8)
        grade = random.randint(60, 100)
        date_received = (datetime.now() - timedelta(days=random.randint(1, 365))).strftime('%Y-%m-%d')
        cursor.execute('INSERT INTO grades (student_id, subject_id, grade, date_received) VALUES (?, ?, ?, ?)',
                       (student_id, subject_id, grade, date_received))
conn.commit()
conn.close()
print("База даних 'university.db' успішно створена та наповнена!")