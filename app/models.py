from . import db
from flask_login import UserMixin

class Profile(db.Model, UserMixin):
    __tablename__ = "profiles"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(20), nullable=False)
    email = db.Column(db.String(30), unique=True, nullable=False)
    password = db.Column(db.String(1000), nullable=False)

    ad_notify = db.relationship('Ad_Notify', back_populates="profile")

class Ad_Notify(db.Model):
    __tablename__ = "ads_notify"
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(50), nullable=False, unique=True)
    link_img = db.Column(db.String(50), nullable=False)
    desc = db.Column(db.String(100), nullable=False)
    date_create = db.Column(db.String(20), nullable=False) 

    profile = db.relationship('Profile', back_populates="ad_notify")
    profile_id = db.Column(db.Integer, db.ForeignKey("profiles.id"))
