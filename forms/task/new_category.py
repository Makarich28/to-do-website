from flask_wtf import FlaskForm
from wtforms import StringField, BooleanField, SelectField, SubmitField
from wtforms.validators import DataRequired


class NewCategoryForm(FlaskForm):
    new_category = StringField("Добавить категорию", validators=[DataRequired()])
    submit_new_category = SubmitField("Добавить")

