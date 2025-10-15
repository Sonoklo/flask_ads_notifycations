

from flask import Blueprint,render_template,request, redirect, url_for, flash
from flask_login import login_user, logout_user, current_user, login_required
from .models import Profile,Ad_Notify
from . import db
from werkzeug.security import generate_password_hash, check_password_hash
from .utils import anonymous_required
import datetime

bp = Blueprint("auth", __name__, url_prefix="/auth")

@bp.route("/register", methods=["GET", "POST"])
@anonymous_required
def register():
    if current_user.is_authenticated:
        return redirect(url_for("profile.profile"))

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        password = request.form.get("password", "")

        if not name or not email or not password:
            flash("Name, email and password are required fields.")
            return render_template("register.html")

        existing_profile = Profile.query.filter_by(email=email).first()
        if existing_profile:
            flash("An account with this email already exists.")
            return render_template("register.html")
        
        hashed_password = generate_password_hash(password)
        new_profile = Profile(name=name, email=email, password=hashed_password)
        db.session.add(new_profile)
        db.session.commit()
        login_user(new_profile)
        return redirect(url_for("profile.profile"))

    return render_template("register.html")

@bp.route("/login", methods=["GET", "POST"])
@anonymous_required
def login():
    if current_user.is_authenticated:
        return redirect(url_for("profile.profile"))
    if request.method == "POST":
        if request.form["email"] != "" and request.form["password"] != "":
            profile = Profile.query.filter(Profile.email == request.form["email"]).first()
            if profile:
                if check_password_hash(profile.password, request.form["password"]):
                    login_user(profile)
                    return redirect(url_for("profile.profile"))
                flash("That password is incorrect")
            flash("Account with that email not exist ")    
        flash("Email and password are required field")
    return render_template("login.html")

@bp.route("/logout")
def logout():
    logout_user()
    return redirect(url_for("auth.login"))


