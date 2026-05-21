import datetime
import sqlalchemy
from extensions import SqlAlchemyBase
from sqlalchemy import orm
from .users_to_categories import Users_to_categories


class Category(SqlAlchemyBase):
    __tablename__ = "categories"

    id = sqlalchemy.Column(sqlalchemy.Integer, primary_key=True, autoincrement=True)
    title = sqlalchemy.Column(sqlalchemy.String, nullable=False)

    tasks = orm.relationship("Task", back_populates="category")
    users = orm.relationship("User", secondary=Users_to_categories, back_populates="saved_categories")

