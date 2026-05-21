from models.task import Task
from models.category import Category


def get_user_tasks_query(db_sess, user_id):
    return db_sess.query(Task).filter(
        Task.user_id == user_id, Task.is_deleted == False
    )


def apply_status_filter(query, status):
    if status == "completed":
        query = query.filter(Task.completed == True)

    elif status == "uncompleted":
        query = query.filter(Task.completed == False)

    return query


def apply_category_filter(query, category):
    if category != "all":
        query = query.filter(
            Task.category_id == int(category)
        )

    return query


def apply_sorting(query, sort):
    if sort == "importance_desc":
        query = query.order_by(
            Task.completed.asc(),
            Task.importance_level.desc()
        )

    elif sort == "importance_asc":
        query = query.order_by(
            Task.completed.asc(),
            Task.importance_level.asc()
        )

    elif sort == "date_desc":
        query = query.order_by(
            Task.completed.asc(),
            Task.created_date.desc()
        )

    return query


def get_task_by_id(db_sess, task_id):
    return db_sess.query(Task).filter(
        Task.id == task_id,
        Task.is_deleted == False
    ).first()


def get_user_task(db_sess, task_id, user_id):
    return db_sess.query(Task).filter(
        Task.id == task_id,
        Task.user_id == user_id,
        Task.is_deleted == False
    ).first()


def create_task(
        db_sess,
        title,
        category,
        importance_level,
        user_id,
        completed
):
    task = Task(
        title=title,
        category=category,
        importance_level=importance_level,
        user_id=user_id,
        completed=completed
    )

    db_sess.add(task)
    db_sess.commit()

    return task


def update_task(
        db_sess,
        task,
        title,
        category_id,
        importance_level,
        completed
):
    task.title = title
    task.category_id = category_id
    task.importance_level = importance_level
    task.completed = completed

    db_sess.commit()

    return task


def delete_task(db_sess, task):
    task.is_deleted = True
    db_sess.commit()


def get_importance_names():
    return {
        0: "Не важно",
        1: "Низкий",
        2: "Средний",
        3: "Высокий",
        4: "Срочно"
    }
