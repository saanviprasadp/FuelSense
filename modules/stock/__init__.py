from flask import Blueprint

stock_bp = Blueprint("stock", __name__)

from . import routes  # noqa: E402,F401  (loads this module's pages)
