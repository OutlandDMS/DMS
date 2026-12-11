"""
Outland DMS - application factory (flat single-folder build).

Templates, CSS, JS, and the logo are all embedded in templates_data.py so the
project has NO subfolders and NO binary files. This makes it deploy cleanly
even when uploaded through GitHub's web interface.
"""
from flask import Flask, redirect, url_for, jsonify
from flask_login import current_user
from jinja2 import DictLoader

from config import Config
from extensions import db, login_manager, migrate
from models import User
from templates_data import TEMPLATES, CSS, JS, LOGO_SVG


def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Serve templates from the embedded dict instead of a templates/ folder
    app.jinja_loader = DictLoader(TEMPLATES)

    # init extensions
    db.init_app(app)
    login_manager.init_app(app)
    migrate.init_app(app, db)

    @login_manager.user_loader
    def load_user(user_id):
        return db.session.get(User, int(user_id))

    # register blueprints
    from auth import auth_bp
    from routes import main_bp
    from api import api_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(main_bp)
    app.register_blueprint(api_bp)

    # health check for Railway
    @app.route("/healthz")
    def healthz():
        try:
            db.session.execute(db.text("SELECT 1"))
            return jsonify(status="ok"), 200
        except Exception as e:
            return jsonify(status="error", detail=str(e)), 500

    @app.route("/")
    def index():
        if current_user.is_authenticated:
            return redirect(url_for("main.dashboard"))
        return redirect(url_for("auth.login"))

    # make embedded assets + settings available in every template
    @app.context_processor
    def inject_globals():
        from models import Setting
        from scoping import current_dealership_id
        from flask_login import current_user
        did = None
        try:
            if current_user.is_authenticated:
                did = current_dealership_id()
        except Exception:
            did = None
        custom_logo = Setting.get("logo_data", "", did) if did else ""
        theme = Setting.get("theme", "dark", did) if did else "dark"
        return {
            "CSS": CSS,
            "JS": JS,
            "LOGO_SVG": LOGO_SVG,
            "CUSTOM_LOGO": custom_logo,
            "THEME": theme,
            "dealership_name": Setting.get("dealership_name", "Outland DMS", did),
            "invoice_prefix": Setting.get("invoice_prefix", "OL", did),
        }

    return app


# WSGI entrypoint expects `app`
app = create_app()
