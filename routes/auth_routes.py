import logging

from extensions import create_session
from flask_login import login_required, logout_user, current_user, login_user
from flask import redirect, render_template, request, abort, Blueprint

from models import *
from forms import *
from service import *

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    filename="logs/auth.log",
    filemode="a",
    encoding="utf-8"
)

auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    logging.info("Register page opened")

    form = RegisterForm()

    if form.validate_on_submit():
        db = create_session()

        logging.info(f"Registration attempt: {form.name.data}")

        user = get_user_by_name(db, form.name.data)

        if user:
            logging.warning(f"User already exists: {form.name.data}")

            return render_template(
                "register.html",
                form=form,
                message="Пользователь уже существует"
            )

        user = create_user(
            db,
            form.name.data,
            form.password.data
        )

        logging.info(f"User registered successfully: {user.name}")

        return redirect("/login")

    if request.method == "POST":
        logging.warning(f"Register form validation failed: {form.errors}")

    return render_template("register.html", form=form)


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    logging.info("Login page opened")

    form = LoginForm()

    if form.validate_on_submit():
        db = create_session()

        logging.info(f"Login attempt: {form.name.data}")

        user = get_user_by_name(
            db,
            form.name.data
        )

        if validate_user_password(user, form.password.data):
            login_user(user, remember=form.remember.data)

            logging.info(f"Successful login: {user.name}")

            return redirect("/")

        else:
            logging.warning(f"Failed login attempt: {form.name.data}")

            return render_template(
                "login.html",
                form=form,
                message="Неверный логин или пароль"
            )

    if request.method == "POST":
        logging.warning(f"Login form validation failed: {form.errors}")

    return render_template("login.html", form=form)


@auth_bp.route("/logout")
@login_required
def logout():
    logging.info(f"User logged out: {current_user.name}")

    logout_user()

    return redirect("/")
