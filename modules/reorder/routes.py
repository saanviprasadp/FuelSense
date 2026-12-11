"""Saanvi: dashboard, reorder suggestions, crude oil report."""
from flask import render_template
from flask_login import login_required

from . import reorder_bp


@reorder_bp.route("/dashboard")
@login_required
def dashboard():
    return render_template("coming_soon.html", page="Dashboard")


@reorder_bp.route("/reorder")
@login_required
def reorder():
    return render_template("coming_soon.html", page="Reorder suggestions")


@reorder_bp.route("/crude-report")
@login_required
def crude_report():
    return render_template("coming_soon.html", page="Crude oil impact report")
