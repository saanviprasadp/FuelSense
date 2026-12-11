from flask import Blueprint

forecast_bp = Blueprint("forecast", __name__)

from . import routes  # noqa: E402,F401  (loads this module's pages)
