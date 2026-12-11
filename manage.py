"""
Management CLI for Outland DMS (multi-dealership).

  python manage.py init-db        # create tables + the superadmin account
  python manage.py create-admin   # (re)create the superadmin from env vars
  python manage.py reset-db       # DROP ALL TABLES then re-init (destructive!)

The system starts BLANK: no sales, no customers, no dealerships. You log in as
the superadmin and create dealerships (each with their own admin) from the
Dealerships tab.
"""
import sys
from app import app
from extensions import db
from config import Config
from models import User


def _create_superadmin():
    username = Config.ADMIN_USERNAME
    email = Config.ADMIN_EMAIL
    password = Config.ADMIN_PASSWORD

    existing = User.query.filter_by(username=username).first()
    if existing:
        # make sure they are a superadmin
        if existing.role != "superadmin":
            existing.role = "superadmin"
            existing.dealership_id = None
            db.session.commit()
            print(f"  - upgraded '{username}' to superadmin")
        else:
            print(f"  - superadmin '{username}' already exists - skipping")
        return

    if not password:
        print("  ! ADMIN_PASSWORD env var not set - NOT creating superadmin.")
        print("    Set ADMIN_PASSWORD then redeploy, or run create-admin.")
        return

    admin = User(username=username, email=email, role="superadmin",
                 dealership_id=None)
    admin.set_password(password)
    db.session.add(admin)
    db.session.commit()
    print(f"  + created superadmin '{username}' ({email})")


def _sql_type(col):
    """Best-effort SQL type for a new column, for Postgres and SQLite."""
    from sqlalchemy import Integer, String, Float, Boolean, Date, DateTime, Text
    t = col.type
    if isinstance(t, Integer):
        return "INTEGER"
    if isinstance(t, Float):
        return "DOUBLE PRECISION"
    if isinstance(t, Boolean):
        return "BOOLEAN"
    if isinstance(t, Date):
        return "DATE"
    if isinstance(t, DateTime):
        return "TIMESTAMP"
    if isinstance(t, Text):
        return "TEXT"
    if isinstance(t, String):
        length = getattr(t, "length", None)
        return f"VARCHAR({length})" if length else "VARCHAR"
    return "VARCHAR"


def _auto_migrate():
    """
    Add any columns that exist on the models but are missing from the live
    database. This makes deploys self-healing: when we add a new column to a
    model, it is created on the existing table instead of crashing. It never
    drops or alters existing columns, so it is safe and non-destructive.
    """
    from sqlalchemy import inspect, text
    insp = inspect(db.engine)
    existing_tables = set(insp.get_table_names())
    added = 0

    for table_name, table in db.metadata.tables.items():
        if table_name not in existing_tables:
            continue  # create_all handles brand-new tables
        have = {c["name"] for c in insp.get_columns(table_name)}
        for col in table.columns:
            if col.name in have:
                continue
            coltype = _sql_type(col)
            # build a default clause so existing rows get a sensible value
            default_sql = ""
            if col.default is not None and getattr(col.default, "arg", None) is not None \
                    and not callable(col.default.arg):
                val = col.default.arg
                if isinstance(val, bool):
                    default_sql = f" DEFAULT {'TRUE' if val else 'FALSE'}"
                elif isinstance(val, str):
                    default_sql = f" DEFAULT '{val}'"
                elif isinstance(val, (int, float)):
                    default_sql = f" DEFAULT {val}"
            ddl = f'ALTER TABLE {table_name} ADD COLUMN {col.name} {coltype}{default_sql}'
            try:
                with db.engine.begin() as conn:
                    conn.execute(text(ddl))
                print(f"  + added column {table_name}.{col.name} ({coltype})")
                added += 1
            except Exception as e:
                print(f"  ! could not add {table_name}.{col.name}: {e}")

    if added == 0:
        print("  - schema already up to date")
    else:
        print(f"  + auto-migration added {added} column(s)")


def init_db():
    with app.app_context():
        print("Initializing database... [BUILD 2026-12-11-esign-v6]")
        db.create_all()
        print("  + tables created")
        _auto_migrate()
        _create_superadmin()
        print("Done. System starts blank - log in and create dealerships.")


def create_admin():
    with app.app_context():
        db.create_all()
        _auto_migrate()
        _create_superadmin()


def reset_db():
    with app.app_context():
        print("DROPPING ALL TABLES...")
        db.drop_all()
        db.create_all()
        _create_superadmin()
        print("Database reset complete.")


COMMANDS = {"init-db": init_db, "create-admin": create_admin, "reset-db": reset_db}

if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "init-db"
    fn = COMMANDS.get(cmd)
    if not fn:
        print(f"Unknown command: {cmd}")
        print("Available:", ", ".join(COMMANDS))
        sys.exit(1)
    fn()
