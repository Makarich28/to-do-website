from models.user import User


def get_user_by_name(db_sess, username):
    return db_sess.query(User).filter(User.name == username).first()


def create_user(db_sess, username, password):
    user = User(name=username)
    user.set_password(password)

    db_sess.add(user)
    db_sess.commit()

    return user


def validate_user_password(user, password):
    if not user:
        return False

    return user.check_password(password)