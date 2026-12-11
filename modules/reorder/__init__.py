from flask import Blueprint

reorder_bp = Blueprint("reorder", __name__)

from . import routes  # noqa: E402,F401  (loads this module's pages)
