import logging

from extensions import create_session
from flask_login import login_required, current_user
from flask import redirect, render_template, request, abort, Blueprint

from models import *
from forms import *
from service import *

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    filename="logs/main.log",
    filemode="a",
    encoding="utf-8"
)

main_bp = Blueprint("main", __name__)


@main_bp.route("/")
def index():
    if current_user.is_authenticated:
        logging.info(f"Index page opened by user: {current_user.name}")

        db_sess = create_session()

        sort = request.args.get("sort", "importance_desc")
        status = request.args.get("status", "all")
        category = request.args.get("category", "all")

        logging.info(
            f"Filters applied | user={current_user.name} | "
            f"sort={sort} | status={status} | category={category}"
        )

        query = get_user_tasks_query(
            db_sess,
            current_user.id
        )

        query = apply_status_filter(
            query,
            status
        )

        query = apply_category_filter(
            query,
            category
        )

        query = apply_sorting(
            query,
            sort
        )

        tasks = query.all()

        logging.info(
            f"Tasks loaded successfully | "
            f"user={current_user.name} | count={len(tasks)}"
        )

        categories = get_user_categories(
            db_sess,
            current_user.id
        )

        importance_names = get_importance_names()

        all_tasks_count = db_sess.query(Task).filter(
            Task.user_id == current_user.id,
            Task.is_deleted == False
        ).count()

        completed_tasks_count = db_sess.query(Task).filter(
            Task.user_id == current_user.id,
            Task.completed == True,
            Task.is_deleted == False
        ).count()

        completion_percent = 0

        if all_tasks_count > 0:
            completion_percent = round(
                completed_tasks_count / all_tasks_count * 100
            )

        return render_template(
            "index.html",
            tasks=tasks,
            categories=categories,
            current_sort=sort,
            current_status=status,
            current_category=category,
            importance_names=importance_names,

            all_tasks_count=all_tasks_count,
            completed_tasks_count=completed_tasks_count,
            completion_percent=completion_percent
            )
    else:
        return redirect("/login")

@main_bp.route("/new_task", methods=["GET", "POST"])
@login_required
def new_task():
    logging.info(f"New task page opened by user: {current_user.name}")

    form = CreateTaskForm(current_user)
    form_cat = NewCategoryForm()

    db_sess = create_session()

    if form_cat.validate_on_submit() and form_cat.submit_new_category.data:
        logging.info(
            f"Category creation attempt | "
            f"user={current_user.name} | "
            f"title={form_cat.new_category.data}"
        )

        new_cat = create_category(
            db_sess,
            form_cat.new_category.data,
            current_user.id
        )

        logging.info(
            f"Category created successfully | "
            f"user={current_user.name} | "
            f"category_id={new_cat.id}"
        )

        return redirect("/new_task")

    if form.validate_on_submit() and form.submit.data:
        logging.info(
            f"Task creation attempt | "
            f"user={current_user.name} | "
            f"title={form.title.data}"
        )

        category = get_user_category(
            db_sess,
            form.category.data,
            current_user.id
        )

        task = create_task(
            db_sess,
            title=form.title.data,
            category=category,
            importance_level=form.importance.data,
            user_id=current_user.id,
            completed=form.completed.data
        )

        logging.info(
            f"Task created successfully | "
            f"user={current_user.name} | "
            f"task_id={task.id}"
        )

        return redirect("/")

    if request.method == "POST":
        logging.warning(
            f"Task form validation failed | "
            f"user={current_user.name} | "
            f"errors={form.errors}"
        )

    return render_template(
        "new_task.html",
        form=form,
        category_form=form_cat
    )


@main_bp.route("/edit_task/<int:task_id>", methods=["GET", "POST"])
@login_required
def edit_task(task_id):
    logging.info(
        f"Edit task page opened | "
        f"user={current_user.name} | "
        f"task_id={task_id}"
    )

    form = EditTaskForm(current_user)
    form_cat = NewCategoryForm()

    db_sess = create_session()

    task = get_user_task(
        db_sess,
        task_id,
        current_user.id
    )

    if request.method == "GET":
        if task:
            logging.info(
                f"Task loaded for editing | "
                f"user={current_user.name} | "
                f"task_id={task.id}"
            )

            form.title.data = task.title
            form.importance.data = task.importance_level
            form.category.data = task.category_id
            form.completed.data = task.completed

        else:
            logging.warning(
                f"Task not found for editing | "
                f"user={current_user.name} | "
                f"task_id={task_id}"
            )

            abort(404)

    if form_cat.submit_new_category.data and form_cat.new_category.data:
        logging.info(
            f"Category creation attempt during task editing | "
            f"user={current_user.name} | "
            f"title={form_cat.new_category.data}"
        )

        new_cat = create_category(
            db_sess,
            form_cat.new_category.data,
            current_user.id
        )

        logging.info(
            f"Category created successfully during editing | "
            f"user={current_user.name} | "
            f"category_id={new_cat.id}"
        )

        return redirect("/edit_task")

    if form.validate_on_submit() and form.submit.data:
        if task:
            logging.info(
                f"Task update attempt | "
                f"user={current_user.name} | "
                f"task_id={task.id}"
            )

            update_task(
                db_sess,
                task,
                form.title.data,
                form.category.data,
                form.importance.data,
                form.completed.data
            )

            logging.info(
                f"Task updated successfully | "
                f"user={current_user.name} | "
                f"task_id={task.id}"
            )

            return redirect("/")

        else:
            logging.warning(
                f"Task not found during update | "
                f"user={current_user.name} | "
                f"task_id={task_id}"
            )

            abort(404)

    if request.method == "POST":
        logging.warning(
            f"Edit task form validation failed | "
            f"user={current_user.name} | "
            f"errors={form.errors}"
        )

    return render_template(
        'edit_task.html',
        form=form,
        category_form=form_cat
    )


@main_bp.route("/delete_task/<int:task_id>", methods=["GET", "POST"])
@login_required
def delete_task(task_id):
    logging.info(
        f"Delete task request | "
        f"user={current_user.name} | "
        f"task_id={task_id}"
    )

    db_sess = create_session()

    task = get_task_by_id(
        db_sess,
        task_id
    )

    user = db_sess.get(User, current_user.id)

    if task:
        if task.user_id == user.id:
            delete_task(
                db_sess,
                task
            )

            logging.info(
                f"Task deleted successfully | "
                f"user={current_user.name} | "
                f"task_id={task_id}"
            )

            return redirect("/")

        else:
            logging.warning(
                f"Forbidden task delete attempt | "
                f"user={current_user.name} | "
                f"task_id={task_id}"
            )

            abort(403, "Access denied")

    else:
        logging.warning(
            f"Task not found during delete | "
            f"user={current_user.name} | "
            f"task_id={task_id}"
        )

        abort(404)
