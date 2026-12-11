"""Harika: sales forecast and model comparison."""
from flask import render_template
from flask_login import login_required

from . import forecast_bp


@forecast_bp.route("/forecast")
@login_required
def forecast():
    return render_template("coming_soon.html", page="Sales forecast")


@forecast_bp.route("/models")
@login_required
def models():
    return render_template("coming_soon.html", page="Model comparison")
