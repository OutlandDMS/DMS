"""
Authentication + user & dealership management.

- superadmin: create dealerships and their admin accounts (Dealerships tab)
- admin: create staff/admin users for their own dealership (Users tab)
- staff: no management
"""
from functools import wraps
from flask import (
    Blueprint, render_template, redirect, url_for, request, flash, abort
)
from flask_login import login_user, logout_user, login_required, current_user

from extensions import db
from models import User, Dealership

auth_bp = Blueprint("auth", __name__)


def admin_required(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        if not current_user.is_authenticated or not current_user.is_admin:
            abort(403)
        return f(*args, **kwargs)
    return wrapper


def superadmin_required(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        if not current_user.is_authenticated or not current_user.is_superadmin:
            abort(403)
        return f(*args, **kwargs)
    return wrapper


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        if current_user.is_generator:
            return redirect(url_for("main.gen_submit"))
        return redirect(url_for("main.dashboard"))
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        remember = bool(request.form.get("remember"))
        user = User.query.filter(
            (User.username == username) | (User.email == username)
        ).first()
        if user and user.check_password(password):
            login_user(user, remember=remember)
            if user.is_generator:
                return redirect(url_for("main.gen_submit"))
            return redirect(request.args.get("next") or url_for("main.dashboard"))
        flash("Invalid username or password.", "danger")
    return render_template("login.html")


@auth_bp.route("/logout")
@login_required
def logout():
    logout_user()
    flash("You have been signed out.", "info")
    return redirect(url_for("auth.login"))


# -- USERS (admin: manage users in their own dealership) ----------------------
@auth_bp.route("/users")
@login_required
@admin_required
def users():
    if current_user.is_superadmin:
        # superadmin sees all users grouped, but normally uses Dealerships tab
        all_users = User.query.order_by(User.created_at.desc()).all()
    else:
        all_users = User.query.filter_by(
            dealership_id=current_user.dealership_id
        ).order_by(User.created_at.desc()).all()
    return render_template("users.html", users=all_users)


@auth_bp.route("/users/create", methods=["POST"])
@login_required
@admin_required
def create_user():
    username = request.form.get("username", "").strip()
    email = request.form.get("email", "").strip()
    password = request.form.get("password", "")
    role = request.form.get("role", "staff")

    if role not in ("staff", "admin", "generator"):
        role = "staff"
    if not username or not password:
        flash("Username and password are required.", "danger")
        return redirect(url_for("auth.users"))
    if User.query.filter((User.username == username) | (User.email == email)).first():
        flash("A user with that username or email already exists.", "danger")
        return redirect(url_for("auth.users"))

    u = User(username=username, email=email, role=role,
             dealership_id=current_user.dealership_id)
    u.set_password(password)

    # Lead generators are NOT sales reps: they submit leads and earn a lead
    # commission (default 1.5%). Store their rate on the user and skip rep creation.
    if role == "generator":
        try:
            u.commission_rate = float(request.form.get("commission_rate", "1.5") or 1.5)
        except (TypeError, ValueError):
            u.commission_rate = 1.5
        db.session.add(u)
        db.session.commit()
        flash(f"Lead generator '{username}' created "
              f"({u.commission_rate}% commission).", "success")
        return redirect(url_for("auth.users"))

    db.session.add(u)

    # Also add this user as a sales rep for the dealership, so they show up in
    # Commissions and can be assigned to sales. Commission rate is prompted on
    # the add-user form (defaults to the dealership default).
    from models import Rep, Setting
    default_rate = Setting.get("commission_rate", "10", current_user.dealership_id)
    try:
        rate = float(request.form.get("commission_rate", default_rate) or default_rate)
    except (TypeError, ValueError):
        rate = float(default_rate or 10)

    # split username into first/last as a starting point for the rep name
    parts = username.replace(".", " ").replace("_", " ").split(" ", 1)
    rep = Rep(
        dealership_id=current_user.dealership_id,
        fname=parts[0].capitalize(),
        lname=parts[1].capitalize() if len(parts) > 1 else "",
        email=email, rate=rate,
    )
    db.session.add(rep)
    db.session.commit()
    flash(f"User '{username}' created and added as a sales rep.", "success")
    return redirect(url_for("auth.users"))


@auth_bp.route("/users/<int:user_id>/delete", methods=["POST"])
@login_required
@admin_required
def delete_user(user_id):
    if user_id == current_user.id:
        flash("You can't delete your own account.", "danger")
        return redirect(url_for("auth.users"))
    u = db.session.get(User, user_id)
    # admins can only delete users in their own dealership
    if u and (current_user.is_superadmin or u.dealership_id == current_user.dealership_id):
        db.session.delete(u)
        db.session.commit()
        flash("User deleted.", "info")
    return redirect(url_for("auth.users"))


@auth_bp.route("/account/password", methods=["POST"])
@login_required
def change_password():
    current = request.form.get("current_password", "")
    new = request.form.get("new_password", "")
    if not current_user.check_password(current):
        flash("Current password is incorrect.", "danger")
    elif len(new) < 6:
        flash("New password must be at least 6 characters.", "danger")
    else:
        current_user.set_password(new)
        db.session.commit()
        flash("Password updated.", "success")
    return redirect(url_for("main.settings"))


# -- DEALERSHIPS (superadmin only) --------------------------------------------
@auth_bp.route("/dealerships")
@login_required
@superadmin_required
def dealerships():
    deals = Dealership.query.order_by(Dealership.name).all()
    return render_template("dealerships.html", dealerships=deals)


@auth_bp.route("/dealerships/create", methods=["POST"])
@login_required
@superadmin_required
def create_dealership():
    name = request.form.get("name", "").strip()
    prefix = request.form.get("prefix", "").strip() or "OL"
    admin_user = request.form.get("admin_username", "").strip()
    admin_email = request.form.get("admin_email", "").strip()
    admin_pass = request.form.get("admin_password", "")

    if not name:
        flash("Dealership name is required.", "danger")
        return redirect(url_for("auth.dealerships"))
    if not admin_user or not admin_pass:
        flash("An admin username and password are required for the new dealership.", "danger")
        return redirect(url_for("auth.dealerships"))
    if User.query.filter((User.username == admin_user) | (User.email == admin_email)).first():
        flash("That admin username or email is already taken.", "danger")
        return redirect(url_for("auth.dealerships"))

    deal = Dealership(name=name, invoice_prefix=prefix[:8],
                      email=admin_email, phone=request.form.get("phone", ""))
    db.session.add(deal)
    db.session.flush()  # get deal.id

    admin = User(username=admin_user, email=admin_email, role="admin",
                 dealership_id=deal.id)
    admin.set_password(admin_pass)
    db.session.add(admin)
    db.session.commit()
    flash(f"Dealership '{name}' created with admin '{admin_user}'.", "success")
    return redirect(url_for("auth.dealerships"))


@auth_bp.route("/dealerships/<int:did>/delete", methods=["POST"])
@login_required
@superadmin_required
def delete_dealership(did):
    from models import Sale, Quote, Customer, Rep, Inventory, Setting
    deal = db.session.get(Dealership, did)
    if deal:
        for model in (Sale, Quote, Customer, Rep, Inventory, Setting, User):
            model.query.filter_by(dealership_id=did).delete()
        db.session.delete(deal)
        db.session.commit()
        flash(f"Dealership '{deal.name}' and all its data were deleted.", "info")
    return redirect(url_for("auth.dealerships"))
