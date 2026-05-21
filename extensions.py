from flask_login import LoginManager
import sqlalchemy as sa
import sqlalchemy.orm as orm
from sqlalchemy.orm import Session

SqlAlchemyBase = orm.declarative_base()

__factory = None


def global_init(db_file):
    global __factory

    if __factory:
        return

    if not db_file or not db_file.strip():
        raise Exception("Укажите файл базы данных")

    conn_str = f"sqlite:///{db_file.strip()}"
    print(f"Подключение к базе данных по адресу {conn_str}")

    engine = sa.create_engine(
        conn_str,
        echo=False,
        connect_args={"check_same_thread": False}
    )
    __factory = orm.sessionmaker(bind=engine)

    from models import __all_models

    print("before create_all")

    SqlAlchemyBase.metadata.create_all(engine)

    print("after create_all")


def create_session() -> Session:
    global __factory
    return __factory()


login_manager = LoginManager()


@login_manager.user_loader
def load_user(user_id):
    from models.user import User
    db_sess = create_session()
    return db_sess.get(User, int(user_id))
