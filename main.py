import argparse
from database import SessionLocal
from models import Teacher, Group, Student, Subject

MODELS = {
    'Teacher': Teacher,
    'Group': Group,
    'Student': Student,
    'Subject': Subject
}

def main():
    parser = argparse.ArgumentParser(description='CRUD CLI for University DB')
    parser.add_argument('-a', '--action', choices=['create', 'list', 'update', 'remove'], required=True, help='CRUD action')
    parser.add_argument('-m', '--model', choices=MODELS.keys(), required=True, help='Model name')
    parser.add_argument('-n', '--name', type=str, help='Name of the record')
    parser.add_argument('--id', type=int, help='ID of the record')
    args = parser.parse_args()
    session = SessionLocal()
    Model = MODELS[args.model]

    try:
        if args.action == 'create':
            if not args.name:
                print("Error: -name is required for create action.")
                return
            new_record = Model(name=args.name)
            session.add(new_record)
            session.commit()
            print(f"Created {args.model} with name: {args.name}")
        elif args.action == 'list':
            records = session.query(Model).all()
            for r in records:
                print(f"ID: {r.id}, Name: {r.name}")
        elif args.action == 'update':
            if not args.id or not args.name:
                print("Error: -id and -name are required for update action.")
                return
            record = session.query(Model).filter(Model.id == args.id).first()
            if record:
                record.name = args.name
                session.commit()
                print(f"Updated {args.model} ID {args.id} to new name: {args.name}")
            else:
                print("Record not found.")
        elif args.action == 'remove':
            if not args.id:
                print("Error: -id is required for remove action.")
                return
            record = session.query(Model).filter(Model.id == args.id).first()
            if record:
                session.delete(record)
                session.commit()
                print(f"Removed {args.model} ID {args.id}")
            else:
                print("Record not found.")
                
    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        session.close()

if __name__ == '__main__':
    main()