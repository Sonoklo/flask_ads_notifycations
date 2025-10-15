from flask import current_app as app, request, jsonify,render_template, json, redirect, url_for, flash, Blueprint
from .models import Ad_Notify
from flask_login import current_user, login_required
import datetime
from . import db
import os
from .utils import random_filename
ad_bp = Blueprint("ad", __name__, url_prefix="/ad") 
profile_bp = Blueprint("profile", __name__,url_prefix="/profile")
main_bp = Blueprint("main", __name__,url_prefix="/")

@main_bp.route("/", methods=["GET"])
def main():
    ads_notify = Ad_Notify.query.all()
    return render_template("main.html", ads_notify=ads_notify)

@profile_bp.route("/", methods=["GET"])
@login_required
def profile():
    ads_notify = Ad_Notify.query.filter(Ad_Notify.profile_id == current_user.id).all()
    return render_template("profile.html", ads_notify=ads_notify, current_user=current_user, redigiren="None")

@ad_bp.route("/", methods=["POST"])
@login_required
def create_ad():
    if request.form["title"] != "" and request.form["desc"] != "":
        ad_notify = Ad_Notify.query.filter(Ad_Notify.title == request.form["title"]).first()
        if ad_notify is None:
            file = request.files['photo']
            if file and file.filename != '':
                unique_filename = random_filename()
                
                path = os.path.join(app.root_path, "static", "images", unique_filename)
                file.save(path)
            ad_notify = Ad_Notify(link_img=unique_filename ,title=request.form["title"], desc=request.form["desc"], date_create=str(datetime.datetime.now()), profile_id=current_user.id)
            db.session.add(ad_notify)
            db.session.commit()  
        else:
            flash("Ad notify with taht title npt exist ")
    else:
        flash("Title, description  is requierd fields")
    return redirect("profile.profile")


@ad_bp.route("/<slug>", methods=["GET", "POST"])
@login_required
def ad_edit(slug):
    ad_notify = ad_notify = Ad_Notify.query.filter(Ad_Notify.id==slug, Ad_Notify.profile_id==current_user.id).first()

    if not ad_notify:
        return redirect(url_for("profile.profile"))

    if request.method == "POST":
        new_title = request.form.get("redigiren")
        if new_title != "":
            ad_notify.title = new_title
            db.session.commit()
        else:
            flash("Title is requierd field")
        redigiren = "None"
    else: 
        redigiren=int(slug)
    ads_notify = Ad_Notify.query.filter_by(profile_id=current_user.id).all()
    return render_template("profile.html",ads_notify=ads_notify, current_user=current_user, redigiren=redigiren)
 
@ad_bp.route("/delete/<slug>", methods=["GET"])
@login_required
def delete_post(slug):
    ad_notify = Ad_Notify.query.filter(Ad_Notify.id ==  int(slug), Ad_Notify.profile_id==current_user.id).first()
    if ad_notify:
        db.session.delete(ad_notify)
        db.session.commit()
        return redirect("profile.profile")

    flash("that ad is not exist or that isn t your ad")
    return redirect("profile.profile")
    
