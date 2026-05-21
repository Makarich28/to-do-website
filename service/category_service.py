from models.category import Category
from models.user import User


def get_user_categories(db_sess, user_id):
    return db_sess.query(Category).filter(
        Category.users.any(id=user_id)
    ).all()


def get_user_category(db_sess, category_id, user_id):
    return db_sess.query(Category).filter(
        Category.id == category_id,
        Category.users.any(id=user_id)
    ).first()


def create_category(db_sess, title, user_id):
    category = Category(title=title)

    user = db_sess.get(User, user_id)

    category.users.append(user)

    db_sess.add(category)
    db_sess.commit()

    return category


def detach_category_from_user(db_sess, category_id, user_id):
    category = db_sess.query(Category).filter(
        Category.id == category_id,
        Category.users.any(id=user_id)
    ).first()

    if not category:
        return False

    user = db_sess.get(User, user_id)

    category.users.remove(user)

    db_sess.commit()

    return True
