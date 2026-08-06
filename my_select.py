from sqlalchemy import func, desc
from database import SessionLocal
from models import Student, Grade, Group, Subject, Teacher

session = SessionLocal()

def select_1():
    return session.query(Student.name, func.round(func.avg(Grade.grade), 2).label('avg_grade')) \
        .select_from(Grade).join(Student).group_by(Student.id).order_by(desc('avg_grade')).limit(5).all()

def select_2(subject_id):
    return session.query(Student.name, func.round(func.avg(Grade.grade), 2).label('avg_grade')) \
        .join(Grade).filter(Grade.subject_id == subject_id).group_by(Student.id).order_by(desc('avg_grade')).first()

def select_3(subject_id):
    return session.query(Group.name, func.round(func.avg(Grade.grade), 2).label('avg_grade')) \
        .select_from(Grade).join(Student).join(Group).filter(Grade.subject_id == subject_id) \
        .group_by(Group.name).all()

def select_4():
    return session.query(func.round(func.avg(Grade.grade), 2).label('avg_grade')).scalar()

def select_5(teacher_id):
    return session.query(Subject.name).filter(Subject.teacher_id == teacher_id).all()

def select_6(group_id):
    return session.query(Student.name).filter(Student.group_id == group_id).all()

def select_7(group_id, subject_id):
    return session.query(Student.name, Grade.grade, Grade.date_received) \
        .join(Grade).filter(Student.group_id == group_id, Grade.subject_id == subject_id).all()

def select_8(teacher_id):
    return session.query(func.round(func.avg(Grade.grade), 2).label('avg_grade')) \
        .select_from(Grade).join(Subject).filter(Subject.teacher_id == teacher_id).scalar()

def select_9(student_id):
    return session.query(Subject.name).join(Grade).filter(Grade.student_id == student_id).distinct().all()

def select_10(student_id, teacher_id):
    return session.query(Subject.name).join(Grade).filter(Grade.student_id == student_id, Subject.teacher_id == teacher_id).distinct().all()

def select_11(teacher_id, student_id):
    return session.query(func.round(func.avg(Grade.grade), 2).label('avg_grade')) \
        .join(Subject).filter(Grade.student_id == student_id, Subject.teacher_id == teacher_id).scalar()

def select_12(group_id, subject_id):
    subquery = session.query(func.max(Grade.date_received)) \
        .join(Student).filter(Student.group_id == group_id, Grade.subject_id == subject_id).scalar_subquery()

    return session.query(Student.name, Grade.grade, Grade.date_received) \
        .join(Grade).filter(Student.group_id == group_id, Grade.subject_id == subject_id, Grade.date_received == subquery).all()

if __name__ == '__main__':
    print("-- 1. Топ 5 студентів --")
    print(select_1())
    
    print("\n-- 2. Найкращий студент з предмету 1 --")
    print(select_2(1))
    
    print("\n-- 3. Середній бал у групах з предмету 1 --")
    print(select_3(1))
    
    print("\n-- 4. Середній бал на потоці --")
    print(select_4())