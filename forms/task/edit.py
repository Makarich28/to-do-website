from flask_wtf import FlaskForm
from wtforms import StringField, BooleanField, SelectField, SubmitField
from wtforms.validators import DataRequired


class EditTaskForm(FlaskForm):
    title = StringField('Задача', validators=[DataRequired()])

    category = SelectField("Категория", validators=[DataRequired()], coerce=int)
    importance = SelectField("Важность", choices=[
        (0, "Не важно"), (1, "Низкий приоритет"),
        (2, "Средний приоритет"), (3, "Высокий приоритет"),
        (4, "Срочно")
    ], coerce=int)
    completed = BooleanField("Выполнено")

    submit = SubmitField("Сохранить")

    def __init__(self, user, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.category.choices = [(category.id, category.title) for category in user.saved_categories]
        print(self.category.choices)
