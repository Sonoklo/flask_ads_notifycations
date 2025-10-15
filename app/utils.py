from flask import redirect, url_for
from flask_login import current_user
from functools import wraps
import random
from .models import Ad_Notify
def anonymous_required(func):
    @wraps(func)
    def wrappper(*args, **kwargs):
        if current_user.is_authenticated:
            return redirect(url_for("auth.profile"))
        return func(*args, **kwargs)
    return wrappper

def random_filename():
    random_name=""
    while len(random_name) != 8:
        random_name += chr(random.randint(1, 255))
        if len(random_name) != 8:
            ad_notify = Ad_Notify.query.filter(Ad_Notify.link_img == random_name).first()
            if ad_notify:
                random_name=""
    return(random_name)