from faker import Faker
import random
from datetime import datetime, timedelta
from database import SessionLocal
from models import Group, Teacher, Subject, Student, Grade

fake = Faker('uk_UA')
session = SessionLocal()

def seed_data():
    groups = [Group(name=f"Group-{i}") for i in ['A', 'B', 'C']]
    session.add_all(groups)
    session.commit()

    teachers = [Teacher(name=fake.name()) for _ in range(4)]
    session.add_all(teachers)
    session.commit()

    subject_names = ['Математика', 'Фізика', 'Хімія', 'Історія', 'Мережі', 'Англійська', 'Біологія']
    subjects = [Subject(name=name, teacher_id=random.choice(teachers).id) for name in subject_names]
    session.add_all(subjects)
    session.commit()

    students = [Student(name=fake.name(), group_id=random.choice(groups).id) for _ in range(40)]
    session.add_all(students)
    session.commit()

    for student in students:
        for _ in range(random.randint(10, 20)):
            grade = Grade(
                student_id=student.id,
                subject_id=random.choice(subjects).id,
                grade=random.randint(60, 100),
                date_received=fake.date_between(start_date='-1y', end_date='today')
            )
            session.add(grade)
    session.commit()
    print("Database seeded successfully")

if __name__ == "__main__":
    seed_data()