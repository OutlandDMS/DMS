"""
Helpers for multi-dealership data scoping.

Every data query funnels through current_dealership_id() so a user only ever
touches rows belonging to their own dealership. Superadmins have no dealership
of their own; they manage dealerships and their admins, not sales data.
"""
from flask_login import current_user


def current_dealership_id():
    """The dealership the logged-in user belongs to (None for superadmin)."""
    return getattr(current_user, "dealership_id", None)


def scoped(query, model):
    """Filter a query to the current user's dealership."""
    did = current_dealership_id()
    return query.filter(model.dealership_id == did)
