from flask import Blueprint

auth_bp = Blueprint("auth_chat", __name__)

from . import routes  # noqa: E402,F401  (loads this module's pages)
