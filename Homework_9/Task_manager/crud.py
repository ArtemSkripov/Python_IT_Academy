from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import joinedload

from Python_IT_Academy.Homework_9.Task_manager.database import SessionLocal
from Python_IT_Academy.Homework_9.Task_manager.models import User, Task

# РАБОТА С ПОЛЬЗОВАТЕЛЯМИ

def create_user(name, email):
    with SessionLocal() as session:

        user = User(name=name, email=email)

        session.add(user)

        try:
            session.commit()
            return user

        except IntegrityError:
            session.rollback()
            return None


def get_all_users():
    with SessionLocal() as session:

        users = session.query(User).all()

        return users


def get_user_by_id(user_id):
    with SessionLocal() as session:

        user = session.query(User).filter(User.id == user_id).first()

        return user


def update_user(user_id, new_name, new_email):
    with SessionLocal() as session:

        user = session.query(User).filter(User.id == user_id).first()

        if user is None:
            return False

        user.name = new_name
        user.email = new_email

        try:
            session.commit()
            return True

        except IntegrityError:
            session.rollback()
            return False


def delete_user(user_id):
    with SessionLocal() as session:

        user = session.query(User).filter(User.id == user_id).first()

        if user is None:
            return False

        session.delete(user)
        session.commit()

        return True


# РАБОТА С ЗАДАЧАМИ

def create_task(title, description, user_id):
    with SessionLocal() as session:

        user = session.query(User).filter(User.id == user_id).first()

        if user is None:
            return None

        task = Task(
            title=title,
            description=description,
            user_id=user_id
        )

        session.add(task)
        session.commit()

        return task


def get_all_tasks():
    with SessionLocal() as session:

        tasks = session.query(Task).options(joinedload(Task.user)).all()

        return tasks


def get_user_tasks(user_id):
    with SessionLocal() as session:

        tasks = session.query(Task).options(
            joinedload(Task.user)
        ).filter(Task.user_id == user_id).all()

        return tasks


def update_task_status(task_id, new_status):
    with SessionLocal() as session:

        task = session.query(Task).filter(Task.id == task_id).first()

        if task is None:
            return False

        task.status = new_status

        session.commit()

        return True


def update_task(task_id, new_title, new_description):
    with SessionLocal() as session:

        task = session.query(Task).filter(Task.id == task_id).first()

        if task is None:
            return False

        task.title = new_title
        task.description = new_description

        session.commit()

        return True


def delete_task(task_id):
    with SessionLocal() as session:

        task = session.query(Task).filter(Task.id == task_id).first()

        if task is None:
            return False

        session.delete(task)
        session.commit()

        return True