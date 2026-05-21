import sqlalchemy
from extensions import SqlAlchemyBase


Users_to_categories = sqlalchemy.Table(
    "users_to_categories",
    SqlAlchemyBase.metadata,

    sqlalchemy.Column(
        "user_id",
        sqlalchemy.Integer,
        sqlalchemy.ForeignKey("users.id"),
        primary_key=True
    ),

    sqlalchemy.Column(
        "category_id",
        sqlalchemy.Integer,
        sqlalchemy.ForeignKey("categories.id"),
        primary_key=True
    )
)