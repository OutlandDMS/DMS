# Outland DMS (multi-dealership)

Dealership Management System for barn & steel-building sales.
Flask + PostgreSQL, deploys to Railway. Flat single-folder build (no subfolders,
no binary files) so it uploads cleanly through GitHub's web interface.

## Roles

- superadmin (you): created on first deploy from ADMIN_USERNAME/ADMIN_PASSWORD.
  Sees a "Dealerships" tab. Creates dealerships and their admin logins.
  Has no sales data of its own.
- admin: a dealership's admin. Manages that dealership's staff users and data.
  Sees only their own dealership's sales/customers/etc.
- staff: normal user for one dealership. No user management.

## How it works

1. You log in as the superadmin and go to Dealerships.
2. You create a dealership and its first admin login in one step.
3. That admin logs in (separately) and sees a BLANK system - no sales/customers.
4. The admin imports their existing sales via Settings -> Import. The importer
   reads this app's own JSON exports AND exports from other systems like Shed
   Suite (a raw list of sale records). Cancelled orders are skipped; profit
   defaults to 10% of each sale's pre-tax subtotal.
5. Each dealership's data is completely private to that dealership.

The whole system starts empty. Nothing is seeded.

## Deploy on Railway

1. Get all files into your GitHub repo root.
2. Railway -> New Project -> Deploy from GitHub repo.
3. + New -> Database -> Add PostgreSQL (sets DATABASE_URL automatically).
4. Service -> Variables:
   - SECRET_KEY      = (python -c "import secrets; print(secrets.token_hex(32))")
   - ADMIN_USERNAME  = (your superadmin username, e.g. owner)
   - ADMIN_PASSWORD  = (your superadmin password)   <- REQUIRED
   - FLASK_ENV       = production
   (No SEED_DEMO_DATA needed - the system always starts blank.)
5. Railway runs `python manage.py init-db` as a pre-deploy step (see railway.json),
   which creates tables + the superadmin. It runs AFTER the build, when the
   private network and DATABASE_URL are available.
6. Settings -> Networking -> Generate Domain. Open it, log in as superadmin.

## Importing your sales

Log in as the dealership admin (NOT the superadmin), go to Settings -> Import,
and upload your JSON export. The included file `outland-sales-import.json` is
your 24 existing sales ready to go.

## Commands

    python manage.py init-db       # tables + superadmin (idempotent)
    python manage.py create-admin  # (re)create superadmin from env vars
    python manage.py reset-db      # wipe and reinit (destructive)


## Schema auto-migration

`python manage.py init-db` (run automatically as Railway's preDeployCommand) now
self-heals the schema: it creates missing tables AND adds any new columns that
exist on the models but not yet in the database. This is non-destructive - it
never drops or alters existing columns or data - so adding a new field to a model
no longer requires a destructive `reset-db`. Existing rows get the column's
default value.
