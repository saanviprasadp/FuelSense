"""Aanam: data entry, deliveries, stock history, tank detail, loss alerts."""
from flask import render_template
from flask_login import login_required

from . import stock_bp


@stock_bp.route("/entry")
@login_required
def entry():
    return render_template("coming_soon.html", page="Daily stock entry")


@stock_bp.route("/stock")
@login_required
def history():
    return render_template("coming_soon.html", page="Stock history")


@stock_bp.route("/alerts")
@login_required
def alerts():
    return render_template("coming_soon.html", page="Stock loss alerts")
