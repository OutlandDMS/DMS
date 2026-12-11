"""
JSON API blueprint - all CRUD for sales, quotes, customers, reps, inventory,
plus commissions and data export/import. Every query is scoped to the current
user's dealership.
"""
from datetime import datetime, date
import re

from flask import Blueprint, jsonify, request, Response
from flask_login import login_required, current_user

from extensions import db
from models import (Sale, Quote, Customer, Rep, Inventory, Setting, Lead,
                    Message, SignatureRequest)
from scoping import current_dealership_id, scoped
from config import Config

api_bp = Blueprint("api", __name__, url_prefix="/api")


def _parse_date(s):
    if not s:
        return None
    s = str(s)
    # handle ISO datetimes like 2026-06-22T20:13:21
    if "T" in s:
        s = s.split("T")[0]
    for fmt in ("%Y-%m-%d", "%m/%d/%Y"):
        try:
            return datetime.strptime(s, fmt).date()
        except (ValueError, TypeError):
            continue
    return None


def _f(val, default=0.0):
    try:
        return float(val)
    except (TypeError, ValueError):
        return default


def _did():
    return current_dealership_id()


def _find_customer(name):
    name = (name or "").strip()
    if not name:
        return None
    for c in scoped(Customer.query, Customer).all():
        if c.full_name == name:
            return c
    return None


def _find_rep(name):
    name = (name or "").strip()
    if not name:
        return None
    for r in scoped(Rep.query, Rep).all():
        if r.full_name == name:
            return r
    return None


# -- SALES --------------------------------------------------------------------
@api_bp.route("/sales", methods=["GET"])
@login_required
def list_sales():
    rep = request.args.get("rep")
    month = request.args.get("month")
    search = request.args.get("search", "").lower()
    sort = request.args.get("sort", "date-desc")

    sales = scoped(Sale.query, Sale).all()
    if rep:
        sales = [s for s in sales if (s.rep_name or "") == rep]
    if month:
        sales = [s for s in sales if s.sale_date and s.sale_date.strftime("%Y-%m") == month]
    if search:
        sales = [s for s in sales if search in
                 f"{s.customer_name} {s.type} {s.size} {s.serial} {s.notes}".lower()]

    field, _, direction = sort.partition("-")
    reverse = direction == "desc"
    keymap = {
        "date": lambda s: s.sale_date or date.min,
        "price": lambda s: s.price,
        "profit": lambda s: s.profit,
    }
    sales.sort(key=keymap.get(field, keymap["date"]), reverse=reverse)
    return jsonify([s.to_dict() for s in sales])


@api_bp.route("/sales", methods=["POST"])
@login_required
def create_sale():
    d = request.get_json(force=True)
    cust = _find_customer(d.get("customer", ""))
    rep = _find_rep(d.get("rep", ""))
    s = Sale(
        dealership_id=_did(),
        customer_id=cust.id if cust else None,
        customer_name=d.get("customer", ""),
        category=d.get("category", "Shed"),
        type=d.get("type", "Barn"), size=d.get("size", ""),
        height=d.get("height", ""),
        price=_f(d.get("price")), deposit=_f(d.get("deposit")),
        profit=_f(d.get("profit")),
        sale_date=_parse_date(d.get("date")) or date.today(),
        rep_id=rep.id if rep else None, rep_name=d.get("rep", ""),
        status=d.get("status", "Pending"), serial=d.get("serial", ""),
        notes=d.get("notes", ""),
    )
    db.session.add(s)
    db.session.commit()
    return jsonify(s.to_dict()), 201


@api_bp.route("/sales/<int:sale_id>", methods=["PUT"])
@login_required
def update_sale(sale_id):
    s = scoped(Sale.query, Sale).filter_by(id=sale_id).first_or_404()
    d = request.get_json(force=True)
    cust = _find_customer(d.get("customer", ""))
    rep = _find_rep(d.get("rep", ""))
    s.customer_name = d.get("customer", s.customer_name)
    s.customer_id = cust.id if cust else s.customer_id
    s.category = d.get("category", s.category)
    s.type = d.get("type", s.type)
    s.size = d.get("size", s.size)
    s.height = d.get("height", s.height)
    s.price = _f(d.get("price"), s.price)
    s.deposit = _f(d.get("deposit"), s.deposit)
    s.profit = _f(d.get("profit"), s.profit)
    s.sale_date = _parse_date(d.get("date")) or s.sale_date
    s.rep_id = rep.id if rep else s.rep_id
    s.rep_name = d.get("rep", s.rep_name)
    s.status = d.get("status", s.status)
    s.serial = d.get("serial", s.serial)
    s.notes = d.get("notes", s.notes)
    db.session.commit()
    return jsonify(s.to_dict())


@api_bp.route("/sales/<int:sale_id>", methods=["DELETE"])
@login_required
def delete_sale(sale_id):
    s = scoped(Sale.query, Sale).filter_by(id=sale_id).first_or_404()
    db.session.delete(s)
    db.session.commit()
    return jsonify(deleted=sale_id)


# -- QUOTES -------------------------------------------------------------------
@api_bp.route("/quotes", methods=["GET"])
@login_required
def list_quotes():
    return jsonify([q.to_dict() for q in
                    scoped(Quote.query, Quote).order_by(Quote.id.desc()).all()])


@api_bp.route("/quotes", methods=["POST"])
@login_required
def create_quote():
    d = request.get_json(force=True)
    q = Quote(
        dealership_id=_did(),
        customer=d.get("customer", ""), type=d.get("type", "Barn"),
        size=d.get("size", ""), price=_f(d.get("price")),
        cost=_f(d.get("cost")), profit=_f(d.get("profit")),
        margin=str(d.get("margin", "0")), rep=d.get("rep", ""),
        quote_date=_parse_date(d.get("date")) or date.today(),
        status=d.get("status", "Open"), notes=d.get("notes", ""),
    )
    db.session.add(q)
    db.session.commit()
    return jsonify(q.to_dict()), 201


@api_bp.route("/quotes/<int:quote_id>", methods=["DELETE"])
@login_required
def delete_quote(quote_id):
    q = scoped(Quote.query, Quote).filter_by(id=quote_id).first_or_404()
    db.session.delete(q)
    db.session.commit()
    return jsonify(deleted=quote_id)


# -- CUSTOMERS ----------------------------------------------------------------
@api_bp.route("/customers", methods=["GET"])
@login_required
def list_customers():
    return jsonify([c.to_dict() for c in
                    scoped(Customer.query, Customer).order_by(Customer.fname).all()])


@api_bp.route("/customers", methods=["POST"])
@login_required
def create_customer():
    d = request.get_json(force=True)
    c = Customer(
        dealership_id=_did(),
        fname=d.get("fname", ""), lname=d.get("lname", ""),
        phone=d.get("phone", ""), email=d.get("email", ""),
        city=d.get("city", ""), state=d.get("state", ""), zip=d.get("zip", ""),
        address=d.get("address", ""), dl=d.get("dl", ""), notes=d.get("notes", ""),
    )
    db.session.add(c)
    db.session.commit()
    return jsonify(c.to_dict()), 201


@api_bp.route("/customers/<int:cid>", methods=["PUT"])
@login_required
def update_customer(cid):
    c = scoped(Customer.query, Customer).filter_by(id=cid).first_or_404()
    d = request.get_json(force=True)
    for field in ("fname", "lname", "phone", "email", "city", "state",
                  "zip", "address", "dl", "notes"):
        if field in d:
            setattr(c, field, d[field])
    if "lat" in d:
        c.lat = _f(d["lat"]) or None
    if "lng" in d:
        c.lng = _f(d["lng"]) or None
    db.session.commit()
    return jsonify(c.to_dict())


@api_bp.route("/customers/<int:cid>", methods=["DELETE"])
@login_required
def delete_customer(cid):
    c = scoped(Customer.query, Customer).filter_by(id=cid).first_or_404()
    db.session.delete(c)
    db.session.commit()
    return jsonify(deleted=cid)


# -- REPS ---------------------------------------------------------------------
@api_bp.route("/reps", methods=["GET"])
@login_required
def list_reps():
    out = []
    for r in scoped(Rep.query, Rep).order_by(Rep.fname).all():
        rd = r.to_dict()
        rsales = [s for s in r.sales if s.status != "Cancelled"]
        rd["sales_count"] = len(rsales)
        rd["revenue"] = sum(s.price for s in rsales)
        rd["commission"] = round(rd["revenue"] * r.rate / 100, 2)
        out.append(rd)
    return jsonify(out)


@api_bp.route("/reps", methods=["POST"])
@login_required
def create_rep():
    d = request.get_json(force=True)
    r = Rep(
        dealership_id=_did(),
        fname=d.get("fname", ""), lname=d.get("lname", ""),
        phone=d.get("phone", ""), email=d.get("email", ""),
        rate=_f(d.get("rate"), 10.0), hiredate=_parse_date(d.get("hiredate")),
    )
    db.session.add(r)
    db.session.commit()
    return jsonify(r.to_dict()), 201


@api_bp.route("/reps/<int:rid>", methods=["PUT"])
@login_required
def update_rep(rid):
    r = scoped(Rep.query, Rep).filter_by(id=rid).first_or_404()
    d = request.get_json(force=True)
    for field in ("fname", "lname", "phone", "email"):
        if field in d:
            setattr(r, field, d[field])
    if "rate" in d:
        r.rate = _f(d["rate"], r.rate)
    if "hiredate" in d:
        r.hiredate = _parse_date(d["hiredate"])
    db.session.commit()
    return jsonify(r.to_dict())


@api_bp.route("/reps/<int:rid>", methods=["DELETE"])
@login_required
def delete_rep(rid):
    r = scoped(Rep.query, Rep).filter_by(id=rid).first_or_404()
    db.session.delete(r)
    db.session.commit()
    return jsonify(deleted=rid)


# -- INVENTORY ----------------------------------------------------------------
@api_bp.route("/inventory", methods=["GET"])
@login_required
def list_inventory():
    return jsonify([i.to_dict() for i in
                    scoped(Inventory.query, Inventory).order_by(Inventory.id).all()])


@api_bp.route("/inventory", methods=["POST"])
@login_required
def create_inventory():
    d = request.get_json(force=True)
    i = Inventory(
        dealership_id=_did(),
        name=d.get("name", ""), type=d.get("type", "Barn"),
        size=d.get("size", ""), condition=d.get("condition", "new"),
        roof=d.get("roof", ""), siding=d.get("siding", ""),
        trim=d.get("trim", ""),
        rto_60=_f(d.get("rto_60")), rto_48=_f(d.get("rto_48")),
        rto_36=_f(d.get("rto_36")),
        price=_f(d.get("price")),
        datebuilt=_parse_date(d.get("datebuilt")),
        status=d.get("status", "Available"),
        image_url=d.get("image_url", ""), notes=d.get("notes", ""),
    )
    db.session.add(i)
    db.session.commit()
    return jsonify(i.to_dict()), 201


@api_bp.route("/inventory/<int:iid>", methods=["PUT"])
@login_required
def update_inventory(iid):
    i = scoped(Inventory.query, Inventory).filter_by(id=iid).first_or_404()
    d = request.get_json(force=True)
    for field in ("name", "type", "size", "condition", "roof",
                  "siding", "trim", "status", "image_url", "notes"):
        if field in d:
            setattr(i, field, d[field])
    for f in ("rto_60", "rto_48", "rto_36", "price"):
        if f in d:
            setattr(i, f, _f(d[f], getattr(i, f)))
    if "datebuilt" in d:
        i.datebuilt = _parse_date(d["datebuilt"])
    db.session.commit()
    return jsonify(i.to_dict())


@api_bp.route("/inventory/<int:iid>", methods=["DELETE"])
@login_required
def delete_inventory(iid):
    i = scoped(Inventory.query, Inventory).filter_by(id=iid).first_or_404()
    db.session.delete(i)
    db.session.commit()
    return jsonify(deleted=iid)


# -- COMMISSIONS --------------------------------------------------------------
@api_bp.route("/commissions", methods=["GET"])
@login_required
def commissions():
    base_rate = _f(request.args.get("base"), 10)
    threshold = _f(request.args.get("threshold"), 50000)
    bonus_rate = _f(request.args.get("bonus"), 12)
    period = request.args.get("period", "all")

    today = date.today()
    rows = []
    total_owed = 0.0
    for r in scoped(Rep.query, Rep).order_by(Rep.fname).all():
        rsales = [s for s in r.sales if s.status != "Cancelled"]
        if period == "year":
            rsales = [s for s in rsales if s.sale_date and s.sale_date.year == today.year]
        elif period == "month":
            rsales = [s for s in rsales if s.sale_date
                      and s.sale_date.year == today.year
                      and s.sale_date.month == today.month]
        rev = sum(s.price for s in rsales)
        base = min(rev, threshold) * base_rate / 100
        bonus = max(0, rev - threshold) * bonus_rate / 100
        comm = base + bonus
        total_owed += comm
        rows.append({
            "name": r.full_name, "sales": len(rsales), "revenue": rev,
            "commission": round(comm, 2),
            "rate": bonus_rate if rev >= threshold else base_rate,
            "progress": min(100, round(rev / threshold * 100)) if threshold else 100,
        })
    return jsonify(rows=rows, total_owed=round(total_owed, 2))


# -- EXPORT -------------------------------------------------------------------
@api_bp.route("/export", methods=["GET"])
@login_required
def export_data():
    import json
    payload = {
        "exported_at": datetime.utcnow().isoformat(),
        "sales": [s.to_dict() for s in scoped(Sale.query, Sale).all()],
        "quotes": [q.to_dict() for q in scoped(Quote.query, Quote).all()],
        "customers": [c.to_dict() for c in scoped(Customer.query, Customer).all()],
        "reps": [r.to_dict() for r in scoped(Rep.query, Rep).all()],
        "inventory": [i.to_dict() for i in scoped(Inventory.query, Inventory).all()],
    }
    fname = f"outland-dms-{date.today().isoformat()}.json"
    return Response(json.dumps(payload, indent=2), mimetype="application/json",
                    headers={"Content-Disposition": f"attachment; filename={fname}"})


# -- IMPORT (smart: handles native export AND Shed Suite-style exports) --------
def _normalize_records(data):
    """
    Accepts either:
      - native export: {"sales": [...], "customers": [...], ...}
      - a raw list of sale records from an external system (Shed Suite etc.)
    Returns a dict with normalized customers/reps/sales/inventory/quotes lists.
    """
    if isinstance(data, dict) and "sales" in data:
        return data  # already native shape

    records = data if isinstance(data, list) else data.get("records", [])

    customers, sales = {}, []

    for r in records:
        # --- customer (with full address for the map + delivery on invoices) ---
        cname = (r.get("customer_name") or "").strip()
        if cname and cname not in customers:
            parts = cname.split(" ", 1)
            customers[cname] = {
                "fname": parts[0],
                "lname": parts[1] if len(parts) > 1 else "",
                "phone": r.get("phone_1", "") or "",
                "email": r.get("email", "") or "",
                "city": r.get("delivery_city") or r.get("billing_city") or "",
                "state": r.get("delivery_state") or r.get("billing_state") or r.get("state") or "",
                "zip": r.get("delivery_zip") or r.get("billing_zip") or "",
                "address": r.get("delivery_address") or r.get("billing_address") or "",
                "lat": _f(r.get("delivery_latitude")) or None,
                "lng": _f(r.get("delivery_longitude")) or None,
            }

        # --- sale (rep intentionally NOT imported) ---
        # price: prefer sub_total (pre-tax) which matches dealership accounting
        price = r.get("sub_total")
        if price is None:
            price = r.get("total", 0)
        price = _f(price)
        # profit: 10% of sale total (Outland's cut). Adjustable later per-sale.
        profit = round(price * 0.10, 2)

        # status mapping from Shed Suite -> our statuses
        raw_status = (r.get("status") or "").lower()
        status = {
            "unprocessed": "Pending",
            "in_queue": "Pending",
            "finished_at_shop": "Confirmed",
            "assigned_to_driver": "Confirmed",
            "scheduled_for_delivery": "Confirmed",
            "delivered": "Delivered",
            "cancelled": "Cancelled",
        }.get(raw_status, "Pending")

        # skip cancelled
        if status == "Cancelled":
            continue

        # type from model name (strip the "(SMQ-Z6)" code)
        model = (r.get("model") or "").strip()
        btype = model.split("(")[0].strip() if model else "Barn"

        sales.append({
            "customer": cname,
            "rep": "",
            "type": btype or "Barn",
            "size": r.get("size", "") or "",
            "price": price,
            "profit": profit,
            "date": r.get("date_ordered") or r.get("date_ordered_with_time") or "",
            "status": status,
            "serial": r.get("serial_number", "") or "",
            "notes": f"{r.get('order_type','')} - {r.get('serial_number','')}".strip(" -"),
        })

    return {
        "customers": list(customers.values()),
        "reps": [],
        "sales": sales,
        "inventory": [],
        "quotes": [],
    }


@api_bp.route("/import", methods=["POST"])
@login_required
def import_data():
    """Replace THIS dealership's data with an uploaded export (native or external)."""
    if not current_user.is_admin:
        return jsonify(error="Admin privileges required."), 403

    did = _did()
    raw = request.get_json(force=True)
    d = _normalize_records(raw)

    # wipe only this dealership's rows
    for model in (Sale, Quote, Customer, Rep, Inventory):
        model.query.filter(model.dealership_id == did).delete()
    db.session.commit()

    # customers first (so sales can link)
    cust_lookup = {}
    for c in d.get("customers", []):
        obj = Customer(
            dealership_id=did,
            fname=c.get("fname", ""), lname=c.get("lname", ""),
            phone=c.get("phone", ""), email=c.get("email", ""),
            city=c.get("city", ""), state=c.get("state", ""), zip=c.get("zip", ""),
            address=c.get("address", ""), lat=c.get("lat"), lng=c.get("lng"),
            dl=c.get("dl", ""), notes=c.get("notes", ""),
        )
        db.session.add(obj)
        db.session.flush()
        cust_lookup[obj.full_name] = obj.id

    rep_lookup = {}
    for r in d.get("reps", []):
        obj = Rep(
            dealership_id=did,
            fname=r.get("fname", ""), lname=r.get("lname", ""),
            phone=r.get("phone", ""), email=r.get("email", ""),
            rate=_f(r.get("rate"), 10), hiredate=_parse_date(r.get("hiredate")),
        )
        db.session.add(obj)
        db.session.flush()
        rep_lookup[obj.full_name] = obj.id

    for i in d.get("inventory", []):
        db.session.add(Inventory(
            dealership_id=did,
            name=i.get("name", ""), type=i.get("type", "Barn"),
            size=i.get("size", ""), condition=i.get("condition", "new"),
            roof=i.get("roof", ""), siding=i.get("siding", ""),
            trim=i.get("trim", ""), price=_f(i.get("price")),
            datebuilt=_parse_date(i.get("datebuilt")),
            status=i.get("status", "Available"),
            image_url=i.get("image_url", ""), notes=i.get("notes", ""),
        ))

    for s in d.get("sales", []):
        cname = s.get("customer", "")
        rname = s.get("rep", "")
        db.session.add(Sale(
            dealership_id=did,
            customer_id=cust_lookup.get(cname),
            customer_name=cname, type=s.get("type", "Barn"),
            size=s.get("size", ""), price=_f(s.get("price")),
            profit=_f(s.get("profit")), sale_date=_parse_date(s.get("date")),
            rep_id=rep_lookup.get(rname), rep_name=rname,
            status=s.get("status", "Pending"), serial=s.get("serial", ""),
            notes=s.get("notes", ""),
        ))

    for q in d.get("quotes", []):
        db.session.add(Quote(
            dealership_id=did,
            customer=q.get("customer", ""), type=q.get("type", "Barn"),
            size=q.get("size", ""), price=_f(q.get("price")), cost=_f(q.get("cost")),
            profit=_f(q.get("profit")), margin=str(q.get("margin", "0")),
            rep=q.get("rep", ""), quote_date=_parse_date(q.get("date")),
            status=q.get("status", "Open"), notes=q.get("notes", ""),
        ))

    db.session.commit()
    return jsonify(status="imported",
                   counts={
                       "customers": len(d.get("customers", [])),
                       "reps": len(d.get("reps", [])),
                       "sales": len(d.get("sales", [])),
                   })


# -- INVENTORY IMPORT/EXPORT (tab-separated .txt from Shed Suite) -------------
import re as _re

_INV_STATUS_MAP = {
    "finished_at_shop": "Available",
    "in_queue": "Building",
    "building": "Building",
    "scheduled_for_delivery": "Reserved",
    "assigned_to_driver": "Reserved",
    "delivered": "Sold",
}


def _inv_parse_type(name):
    """'Tru-Valu Utility (SMQ-Z6) 10x16' -> 'Tru-Valu Utility'."""
    t = _re.sub(r"\(.*?\)", "", name or "")     # remove (SMQ-Z6) codes
    t = _re.sub(r"-Z\d+\b", "", t)               # remove -Z1 style codes
    t = _re.sub(r"\d+\s*x\s*\d+\s*$", "", t).strip()  # remove trailing size
    return t or "Building"


def _inv_price(raw):
    """Shed Suite prices are in cents: '412500' -> 4125.00."""
    v = _f(raw)
    return round(v / 100, 2) if v else 0.0


def _inv_date(raw):
    if not raw or str(raw).strip() in ("0", ""):
        return None
    return _parse_date(raw)


def _parse_inventory_txt(text):
    """
    Parse a tab-separated inventory export copied from Shed Suite.
    Expects a header row containing 'Building' and 'Size'. Returns a list of
    inventory dicts ready to insert.
    """
    lines = [ln for ln in text.replace("\r", "").split("\n") if ln.strip()]
    if not lines:
        return []

    header = [h.strip().lower() for h in lines[0].split("\t")]

    def idx(*names):
        for n in names:
            if n in header:
                return header.index(n)
        return None

    i_img = idx("building image", "image")
    i_name = idx("building", "name")
    i_size = idx("size")
    i_cond = idx("condition")
    i_built = idx("date built")
    i_status = idx("status")
    i_price = idx("price")
    i_roof = idx("roof color", "roof")
    i_siding = idx("siding color", "siding")
    i_trim = idx("trim color", "trim")

    # if there's no recognizable header, bail
    if i_name is None or i_size is None:
        return []

    out = []
    for ln in lines[1:]:
        cells = ln.split("\t")

        def cell(i):
            return cells[i].strip() if (i is not None and i < len(cells)) else ""

        name = cell(i_name)
        if not name:
            continue
        raw_status = cell(i_status).lower()
        out.append({
            "name": name,
            "type": _inv_parse_type(name),
            "size": cell(i_size),
            "condition": (cell(i_cond) or "new").lower(),
            "roof": cell(i_roof),
            "siding": cell(i_siding),
            "trim": cell(i_trim),
            "price": _inv_price(cell(i_price)),
            "datebuilt": _inv_date(cell(i_built)),
            "status": _INV_STATUS_MAP.get(raw_status, "Available"),
            "image_url": cell(i_img),
            "notes": "",
        })
    return out


@api_bp.route("/import-inventory", methods=["POST"])
@login_required
def import_inventory():
    """
    Import inventory from a tab-separated .txt pasted/exported from Shed Suite.
    Body: raw text (text/plain) OR JSON {"text": "..."}.
    Query: ?mode=replace (default) or ?mode=append.
    By default, 'delivered' (Sold) items are skipped so only current stock loads;
    pass ?include_sold=1 to keep them.
    """
    if not current_user.is_admin:
        return jsonify(error="Admin privileges required."), 403

    did = _did()
    # accept raw text or JSON
    text = ""
    if request.is_json:
        text = (request.get_json(force=True) or {}).get("text", "")
    if not text:
        text = request.get_data(as_text=True) or ""

    rows = _parse_inventory_txt(text)
    if not rows:
        return jsonify(error="Could not read any inventory rows. Make sure you "
                             "copied the full table including the header row."), 400

    include_sold = request.args.get("include_sold") in ("1", "true", "yes")
    if not include_sold:
        rows = [r for r in rows if r["status"] != "Sold"]

    mode = request.args.get("mode", "replace")
    if mode == "replace":
        Inventory.query.filter(Inventory.dealership_id == did).delete()
        db.session.commit()

    added = 0
    for r in rows:
        db.session.add(Inventory(
            dealership_id=did,
            name=r["name"], type=r["type"], size=r["size"],
            condition=r["condition"], roof=r["roof"], siding=r["siding"],
            trim=r["trim"], price=r["price"], datebuilt=r["datebuilt"],
            status=r["status"], image_url=r["image_url"], notes=r["notes"],
        ))
        added += 1
    db.session.commit()
    return jsonify(status="imported", added=added, mode=mode,
                   skipped_sold=(not include_sold))


@api_bp.route("/export-inventory", methods=["GET"])
@login_required
def export_inventory():
    """Export this dealership's inventory as a tab-separated .txt (Shed Suite-style)."""
    header = ["Building Image", "Building", "Size", "Condition", "Date Built",
              "Status", "Price", "Roof Color", "Siding Color", "Trim Color"]
    rev_status = {v: k for k, v in _INV_STATUS_MAP.items()}
    lines = ["\t".join(header)]
    for i in scoped(Inventory.query, Inventory).order_by(Inventory.size).all():
        row = [
            i.image_url or "",
            i.name or i.type,
            i.size or "",
            i.condition or "new",
            i.datebuilt.strftime("%m/%d/%Y") if i.datebuilt else "0",
            rev_status.get(i.status, "finished_at_shop"),
            str(int(round((i.price or 0) * 100))),  # back to cents
            i.roof or "",
            i.siding or "",
            i.trim or "",
        ]
        lines.append("\t".join(row))
    body = "\n".join(lines)
    fname = f"outland-inventory-{date.today().isoformat()}.txt"
    return Response(body, mimetype="text/plain",
                    headers={"Content-Disposition": f"attachment; filename={fname}"})


# -- LEADS --------------------------------------------------------------------
@api_bp.route("/leads", methods=["GET"])
@login_required
def list_leads():
    status = request.args.get("status")
    leads = scoped(Lead.query, Lead).order_by(Lead.updated_at.desc()).all()
    if status and status != "All":
        leads = [l for l in leads if l.status == status]
    return jsonify([l.to_dict() for l in leads])


@api_bp.route("/leads", methods=["POST"])
@login_required
def create_lead():
    d = request.get_json(force=True)
    lead = Lead(
        dealership_id=_did(),
        name=d.get("name", ""), phone=d.get("phone", ""), email=d.get("email", ""),
        city=d.get("city", ""), state=d.get("state", ""), zip=d.get("zip", ""),
        interest_type=d.get("interest_type", ""), interest_size=d.get("interest_size", ""),
        budget=_f(d.get("budget")), source=d.get("source", ""),
        status=d.get("status", "New"),
        followup_date=_parse_date(d.get("followup_date")), notes=d.get("notes", ""),
    )
    db.session.add(lead)
    db.session.commit()
    return jsonify(lead.to_dict()), 201


@api_bp.route("/leads/<int:lid>", methods=["PUT"])
@login_required
def update_lead(lid):
    lead = scoped(Lead.query, Lead).filter_by(id=lid).first_or_404()
    d = request.get_json(force=True)
    for field in ("name", "phone", "email", "city", "state", "zip",
                  "interest_type", "interest_size", "source", "status", "notes"):
        if field in d:
            setattr(lead, field, d[field])
    if "budget" in d:
        lead.budget = _f(d["budget"], lead.budget)
    if "followup_date" in d:
        lead.followup_date = _parse_date(d["followup_date"])
    db.session.commit()
    return jsonify(lead.to_dict())


@api_bp.route("/leads/<int:lid>", methods=["DELETE"])
@login_required
def delete_lead(lid):
    lead = scoped(Lead.query, Lead).filter_by(id=lid).first_or_404()
    db.session.delete(lead)
    db.session.commit()
    return jsonify(deleted=lid)


@api_bp.route("/leads/<int:lid>/convert", methods=["POST"])
@login_required
def convert_lead(lid):
    """Mark a lead Won and create a customer from it."""
    lead = scoped(Lead.query, Lead).filter_by(id=lid).first_or_404()
    parts = (lead.name or "").split(" ", 1)
    cust = Customer(
        dealership_id=_did(),
        fname=parts[0], lname=parts[1] if len(parts) > 1 else "",
        phone=lead.phone, email=lead.email, city=lead.city,
        state=lead.state, zip=lead.zip,
        notes=f"Converted from lead. Interested in {lead.interest_type} {lead.interest_size}".strip(),
    )
    db.session.add(cust)
    lead.status = "Won"
    db.session.commit()
    return jsonify(status="converted", customer_id=cust.id)


# -- CUSTOMER MAP DATA --------------------------------------------------------
@api_bp.route("/customer-map", methods=["GET"])
@login_required
def customer_map():
    """Customers grouped by city for the Reports map (lat/lng when available)."""
    pts = []
    for c in scoped(Customer.query, Customer).all():
        if c.lat and c.lng:
            pts.append({
                "name": c.full_name, "city": c.city, "state": c.state,
                "lat": c.lat, "lng": c.lng,
                "purchases": len(c.sales),
                "value": sum(s.price for s in c.sales),
            })
    return jsonify(pts)


# -- MARKETING INTELLIGENCE ---------------------------------------------------
@api_bp.route("/marketing", methods=["GET"])
@login_required
def marketing():
    """
    Decision-making engine built from the dealership's own data:
      - listings   : exactly what building/size to post today, ranked by priority
      - cities     : a 0-100 Demand Score per city, grouped High/Med/Low
      - recommendations : 5-10 plain-language action items
    Inputs blended: sales volume, lead volume, close rate, commission revenue,
    and inventory availability.
    """
    from collections import defaultdict
    sales = scoped(Sale.query, Sale).filter(Sale.status != "Cancelled").all()
    leads = scoped(Lead.query, Lead).all()
    inventory = scoped(Inventory.query, Inventory).all()

    def norm_city(s):
        return (s or "").strip().title() or "Unknown"

    def sale_city(sale):
        c = sale.customer
        return norm_city(c.city if c else "") if (c and c.city) else (
            norm_city(c.state) if c and c.state else "Unknown")

    # ---- gather per-city and per-(city,style,size) stats ----
    city_stats = defaultdict(lambda: {
        "units": 0, "rev": 0.0, "commission": 0.0,
        "leads": 0, "won_leads": 0,
    })
    combo = defaultdict(lambda: {"units": 0, "rev": 0.0, "commission": 0.0})

    for s in sales:
        city = sale_city(s)
        cs = city_stats[city]
        cs["units"] += 1
        cs["rev"] += s.price
        cs["commission"] += s.profit  # dealership commission (10% cut)
        style = (s.type or "Unknown").strip() or "Unknown"
        size = (s.size or "").strip()
        ck = (city, style, size)
        combo[ck]["units"] += 1
        combo[ck]["rev"] += s.price
        combo[ck]["commission"] += s.profit

    for l in leads:
        city = norm_city(l.city)
        if city == "Unknown" and not l.city:
            continue
        cs = city_stats[city]
        cs["leads"] += 1
        if l.status == "Won":
            cs["won_leads"] += 1

    # inventory availability per style+size (across the dealership)
    inv_avail = defaultdict(int)
    for i in inventory:
        if (i.status or "").lower() in ("available", "reserved"):
            inv_avail[(i.type.strip() if i.type else "", (i.size or "").strip())] += 1

    # ---- Demand Score per city (0-100) ----
    # Raw components, then normalize each to its own max so one city can't dominate.
    raw = {}
    for city, v in city_stats.items():
        if city == "Unknown":
            continue
        close_rate = (v["won_leads"] / v["leads"]) if v["leads"] else 0
        raw[city] = {
            "units": v["units"],
            "rev": v["rev"],
            "commission": v["commission"],
            "leads": v["leads"],
            "close_rate": close_rate,
        }

    def maxof(key):
        return max((r[key] for r in raw.values()), default=0) or 1

    m_units = maxof("units")
    m_rev = maxof("rev")
    m_comm = maxof("commission")
    m_leads = maxof("leads")

    # weights: sales volume 35, commission 30, revenue 20, leads 10, close rate 5
    city_scores = []
    for city, r in raw.items():
        score = (
            (r["units"] / m_units) * 35 +
            (r["commission"] / m_comm) * 30 +
            (r["rev"] / m_rev) * 20 +
            (r["leads"] / m_leads) * 10 +
            r["close_rate"] * 5
        )
        score = round(min(100, score), 0)
        tier = "High" if score >= 67 else ("Medium" if score >= 34 else "Low")
        city_scores.append({
            "city": city, "score": int(score), "tier": tier,
            "units": r["units"], "revenue": round(r["rev"]),
            "commission": round(r["commission"]),
            "leads": r["leads"],
            "close_rate": round(r["close_rate"] * 100),
        })
    city_scores.sort(key=lambda x: -x["score"])

    score_lookup = {c["city"]: c["score"] for c in city_scores}

    # ---- Today's Listings: best (city, style, size) combos ----
    max_combo_units = max((v["units"] for v in combo.values()), default=1)
    max_combo_comm = max((v["commission"] for v in combo.values()), default=1) or 1
    listings = []
    for (city, style, size), v in combo.items():
        if city == "Unknown":
            continue
        units = v["units"]
        avail = inv_avail.get((style, size), 0)
        demand = score_lookup.get(city, 0)
        # listing priority blends combo volume, commission, city demand, stock
        lscore = (
            (units / max_combo_units) * 40 +
            (v["commission"] / max_combo_comm) * 30 +
            (demand / 100) * 20 +
            (10 if avail > 0 else 0)
        )
        priority = "High" if lscore >= 55 else ("Medium" if lscore >= 30 else "Low")
        listings.append({
            "priority": priority,
            "city": city, "style": style, "size": size,
            "units": units,
            "commission": round(v["commission"]),
            "avg_price": round(v["rev"] / units) if units else 0,
            "in_stock": avail,
            "score": round(lscore, 1),
        })
    listings.sort(key=lambda x: -x["score"])

    # ---- Auto recommendations (5-10 plain items) ----
    recs = []
    if listings:
        top = listings[0]
        recs.append({
            "icon": "fire",
            "text": f"{top['size']} {top['style']} sells best in {top['city']} "
                    f"({top['units']} sold, ${top['commission']:,} commission). List it today."
        })
    # strongest city
    if city_scores:
        top_city = city_scores[0]
        recs.append({
            "icon": "fire",
            "text": f"{top_city['city']} is your strongest market "
                    f"(demand score {top_city['score']}). Focus ad spend here."
        })
    # high-demand combo that is OUT of stock -> stock it
    for l in listings[:8]:
        if l["in_stock"] == 0 and l["priority"] == "High":
            recs.append({
                "icon": "warn",
                "text": f"High demand for {l['size']} {l['style']} in {l['city']} "
                        f"but none in stock. Consider stocking one."
            })
            break
    # best commission style overall (ignore blank/unknown types)
    style_comm = defaultdict(float)
    style_units = defaultdict(int)
    for s in sales:
        st = (s.type or "").strip()
        if not st or st.lower() == "unknown":
            continue
        style_comm[st] += s.profit
        style_units[st] += 1
    if style_comm:
        best_style = max(style_comm.items(), key=lambda x: x[1])
        recs.append({
            "icon": "money",
            "text": f"{best_style[0]} generates the most commission overall "
                    f"(${round(best_style[1]):,} from {style_units[best_style[0]]} sales)."
        })
    # medium-tier city with room to grow
    med = [c for c in city_scores if c["tier"] == "Medium"]
    if med:
        recs.append({
            "icon": "chart",
            "text": f"{med[0]['city']} is a growing market (score {med[0]['score']}). "
                    f"More listings here could push it into your top tier."
        })
    # leads waiting (if any lead data)
    open_leads = [l for l in leads if l.status in ("New", "Hot", "Follow Up")]
    if open_leads:
        recs.append({
            "icon": "chart",
            "text": f"You have {len(open_leads)} open lead(s) to follow up on - "
                    f"warm demand you can close now."
        })
    # inventory aging note
    if inventory:
        avail_count = sum(1 for i in inventory if (i.status or '').lower() == 'available')
        if avail_count:
            recs.append({
                "icon": "chart",
                "text": f"{avail_count} building(s) available in inventory - "
                        f"prioritize listing these to turn stock."
            })

    # ---- Days-to-Sale by building type (turnover) ----
    # Uses inventory items that have a build date and were delivered (sold),
    # measuring datebuilt -> today as a proxy when no delivered date is stored.
    # We approximate using inventory still in stock: age since built.
    from datetime import date as _d
    today2 = _d.today()
    type_days = defaultdict(list)
    for i in inventory:
        if i.datebuilt:
            age = (today2 - i.datebuilt).days
            if 0 <= age < 3650:
                type_days[(i.type or "Other").strip() or "Other"].append(age)
    days_to_sale = []
    for t, ages in type_days.items():
        if ages:
            days_to_sale.append({
                "type": t,
                "avg_days": round(sum(ages) / len(ages)),
                "count": len(ages),
            })
    days_to_sale.sort(key=lambda x: x["avg_days"])

    # ---- Geographic Expansion ----
    # Cities where we HAVE sold (last 12 months) vs cities where we have
    # customers/leads but NO sales (untapped - where to advertise).
    twelve_ago = _d(today2.year - 1, today2.month, today2.day)
    sold_cities = defaultdict(int)
    for s in sales:
        if s.sale_date and s.sale_date >= twelve_ago:
            c = s.customer
            city = norm_city(c.city) if (c and c.city) else "Unknown"
            if city != "Unknown":
                sold_cities[city] += 1

    # Known cities come from actual CUSTOMERS (buyers) only - not open leads/
    # quotes - optionally filtered to the dealer's own state so expansion
    # targets stay local.
    dealer_state = (Setting.get("dealer_state", "", _did()) or "").strip().upper()
    known_cities = set()
    for c in scoped(Customer.query, Customer).all():
        if c.city:
            if dealer_state and c.state and c.state.strip().upper() != dealer_state:
                continue
            known_cities.add(norm_city(c.city))

    sold_set = set(sold_cities.keys())
    untapped = sorted(known_cities - sold_set)
    sold_list = sorted(
        [{"city": c, "sales": n} for c, n in sold_cities.items()],
        key=lambda x: -x["sales"])

    return jsonify(
        listings=listings,
        cities=city_scores,
        recommendations=recs[:10],
        days_to_sale=days_to_sale,
        expansion={"sold": sold_list, "untapped": untapped},
    )


# -- LOGO + THEME (per dealership) --------------------------------------------
@api_bp.route("/branding", methods=["GET"])
@login_required
def get_branding():
    did = _did()
    return jsonify(
        logo=Setting.get("logo_data", "", did),
        theme=Setting.get("theme", "dark", did),
    )


@api_bp.route("/branding", methods=["POST"])
@login_required
def set_branding():
    if not current_user.is_admin:
        return jsonify(error="Admin privileges required."), 403
    did = _did()
    d = request.get_json(force=True)
    if "logo" in d:
        Setting.set("logo_data", d["logo"], did)   # data URL string
    if "theme" in d:
        Setting.set("theme", d["theme"], did)
    db.session.commit()
    return jsonify(status="saved")


# -- MESSAGING (Twilio SMS) ---------------------------------------------------
def _digits(num):
    """Normalize a phone number to just digits for matching."""
    return "".join(ch for ch in (num or "") if ch.isdigit())


def _find_lead_by_phone(number, did):
    """Match an inbound number to an existing lead in this dealership."""
    d = _digits(number)
    if not d:
        return None
    for l in Lead.query.filter(Lead.dealership_id == did).all():
        ld = _digits(l.phone)
        if ld and (ld == d or ld[-10:] == d[-10:]):
            return l
    return None


@api_bp.route("/messages", methods=["GET"])
@login_required
def list_messages():
    """All messages for a given lead (?lead_id=) or the whole inbox."""
    lead_id = request.args.get("lead_id")
    q = scoped(Message.query, Message)
    if lead_id:
        q = q.filter(Message.lead_id == int(lead_id))
    msgs = q.order_by(Message.created_at.asc()).all()
    return jsonify([m.to_dict() for m in msgs])


@api_bp.route("/messages/threads", methods=["GET"])
@login_required
def message_threads():
    """One entry per lead with messages: last message + unread count."""
    from collections import defaultdict
    msgs = scoped(Message.query, Message).order_by(Message.created_at.asc()).all()
    by_lead = defaultdict(list)
    for m in msgs:
        by_lead[m.lead_id].append(m)

    threads = []
    total_unread = 0
    for lead_id, items in by_lead.items():
        lead = db.session.get(Lead, lead_id) if lead_id else None
        unread = sum(1 for m in items if m.direction == "in" and not m.read)
        total_unread += unread
        last = items[-1]
        threads.append({
            "lead_id": lead_id,
            "name": lead.name if lead else (last.from_number or "Unknown"),
            "phone": lead.phone if lead else last.from_number,
            "last_body": last.body,
            "last_at": last.created_at.isoformat() if last.created_at else "",
            "last_dir": last.direction,
            "unread": unread,
        })
    threads.sort(key=lambda t: t["last_at"], reverse=True)
    return jsonify(threads=threads, total_unread=total_unread)


@api_bp.route("/messages/send", methods=["POST"])
@login_required
def send_message():
    from twilio_client import send_sms
    did = _did()
    d = request.get_json(force=True)
    lead_id = d.get("lead_id")
    body = (d.get("body") or "").strip()
    to_number = d.get("to_number", "")

    lead = None
    if lead_id:
        lead = scoped(Lead.query, Lead).filter_by(id=int(lead_id)).first()
        if lead and not to_number:
            to_number = lead.phone
    if not body:
        return jsonify(error="Message body is empty."), 400
    if not to_number:
        return jsonify(error="No phone number for this lead."), 400

    ok, info = send_sms(to_number, body)
    msg = Message(
        dealership_id=did, lead_id=lead.id if lead else None,
        direction="out", from_number=Config.TWILIO_FROM_NUMBER,
        to_number=to_number, body=body,
        status="sent" if ok else "failed",
        twilio_sid=info if ok else "", read=True,
    )
    db.session.add(msg)
    db.session.commit()
    if not ok:
        return jsonify(error=info, message=msg.to_dict()), 502
    return jsonify(message=msg.to_dict())


@api_bp.route("/messages/mark-read", methods=["POST"])
@login_required
def mark_messages_read():
    d = request.get_json(force=True)
    lead_id = d.get("lead_id")
    q = scoped(Message.query, Message).filter(Message.direction == "in",
                                              Message.read == False)  # noqa: E712
    if lead_id:
        q = q.filter(Message.lead_id == int(lead_id))
    for m in q.all():
        m.read = True
    db.session.commit()
    return jsonify(status="ok")


# -- COMMISSION SETTINGS (persist per dealership) -----------------------------
@api_bp.route("/commission-settings", methods=["GET"])
@login_required
def get_commission_settings():
    did = _did()
    return jsonify(
        base=Setting.get("comm_base", "10", did),
        threshold=Setting.get("comm_threshold", "50000", did),
        bonus=Setting.get("comm_bonus", "12", did),
        period=Setting.get("comm_period", "all", did),
    )


@api_bp.route("/commission-settings", methods=["POST"])
@login_required
def save_commission_settings():
    if not current_user.is_admin:
        return jsonify(error="Admin privileges required."), 403
    did = _did()
    d = request.get_json(force=True)
    for k, key in [("base", "comm_base"), ("threshold", "comm_threshold"),
                   ("bonus", "comm_bonus"), ("period", "comm_period")]:
        if k in d:
            Setting.set(key, d[k], did)
    db.session.commit()
    return jsonify(status="saved")


# -- DEALER ANALYTICS (monthly expenses + break-even) -------------------------
@api_bp.route("/dealer-analytics", methods=["GET"])
@login_required
def get_dealer_analytics():
    did = _did()
    monthly_expenses = _f(Setting.get("monthly_expenses", "0", did))

    # This month's commission (dealership profit) so far
    today = date.today()
    month_sales = scoped(Sale.query, Sale).filter(Sale.status != "Cancelled").all()
    mtd_commission = sum(
        s.profit for s in month_sales
        if s.sale_date and s.sale_date.year == today.year
        and s.sale_date.month == today.month
    )
    mtd_revenue = sum(
        s.price for s in month_sales
        if s.sale_date and s.sale_date.year == today.year
        and s.sale_date.month == today.month
    )

    net = mtd_commission - monthly_expenses
    return jsonify(
        monthly_expenses=monthly_expenses,
        mtd_commission=round(mtd_commission, 2),
        mtd_revenue=round(mtd_revenue, 2),
        net=round(net, 2),
        broke_even=net >= 0,
        remaining=round(-net, 2) if net < 0 else 0,
    )


@api_bp.route("/dealer-analytics", methods=["POST"])
@login_required
def save_dealer_analytics():
    if not current_user.is_admin:
        return jsonify(error="Admin privileges required."), 403
    did = _did()
    d = request.get_json(force=True)
    if "monthly_expenses" in d:
        Setting.set("monthly_expenses", _f(d["monthly_expenses"]), did)
    db.session.commit()
    return jsonify(status="saved")


# -- DEALER SETTINGS: commission config, monthly expenses, dealer state -------
@api_bp.route("/dealer-settings", methods=["GET"])
@login_required
def get_dealer_settings():
    did = _did()
    return jsonify(
        commission_base=Setting.get("comm_base", "10", did),
        commission_threshold=Setting.get("comm_threshold", "50000", did),
        commission_bonus=Setting.get("comm_bonus", "12", did),
        monthly_expenses=Setting.get("monthly_expenses", "0", did),
        expense_items=Setting.get("expense_items", "", did),
        dealer_state=Setting.get("dealer_state", "", did),
    )


@api_bp.route("/dealer-settings", methods=["POST"])
@login_required
def save_dealer_settings():
    if not current_user.is_admin:
        return jsonify(error="Admin privileges required."), 403
    did = _did()
    d = request.get_json(force=True)
    for key, skey in (
        ("commission_base", "comm_base"),
        ("commission_threshold", "comm_threshold"),
        ("commission_bonus", "comm_bonus"),
        ("monthly_expenses", "monthly_expenses"),
        ("expense_items", "expense_items"),
        ("dealer_state", "dealer_state"),
    ):
        if key in d:
            val = d[key]
            if key == "expense_items" and not isinstance(val, str):
                import json as _json
                val = _json.dumps(val)
            Setting.set(skey, val, did)
    db.session.commit()
    return jsonify(status="saved")


# -- DEALER ANALYTICS: break-even ---------------------------------------------
@api_bp.route("/analytics", methods=["GET"])
@login_required
def analytics():
    """
    Break-even analysis for the current (or selected) month.
    Commission (dealer profit) this month vs. monthly expenses.
    """
    from datetime import date as _d
    did = _did()
    today = _d.today()

    # which month? default current
    ym = request.args.get("month")  # 'YYYY-MM'
    if ym and "-" in ym:
        yr, mo = [int(x) for x in ym.split("-")[:2]]
    else:
        yr, mo = today.year, today.month

    sales = scoped(Sale.query, Sale).filter(Sale.status != "Cancelled").all()
    month_sales = [s for s in sales
                   if s.sale_date and s.sale_date.year == yr and s.sale_date.month == mo]

    revenue = sum(s.price for s in month_sales)
    commission = sum(s.profit for s in month_sales)  # dealership's cut

    # Expenses: itemized list (JSON) if present, else the legacy single number.
    import json as _json
    items_raw = Setting.get("expense_items", "", did)
    expense_breakdown = []
    if items_raw:
        try:
            items = _json.loads(items_raw)
        except Exception:
            items = []
        for it in items:
            label = it.get("label", "")
            kind = it.get("kind", "amount")  # 'amount' or 'percent'
            val = _f(it.get("value"))
            if kind == "percent":
                amt = round(commission * val / 100, 2)  # % of dealer commission
            else:
                amt = val
            expense_breakdown.append({"label": label, "kind": kind,
                                      "value": val, "amount": amt})
        expenses = sum(e["amount"] for e in expense_breakdown)
    else:
        expenses = _f(Setting.get("monthly_expenses", "0", did))

    net = commission - expenses
    pct_to_break_even = (commission / expenses * 100) if expenses else (100 if commission else 0)

    return jsonify(
        month=f"{yr:04d}-{mo:02d}",
        revenue=round(revenue),
        commission=round(commission),
        expenses=round(expenses),
        expense_breakdown=expense_breakdown,
        net=round(net),
        broke_even=net >= 0,
        pct_to_break_even=round(min(pct_to_break_even, 999)),
        sales_count=len(month_sales),
    )


# -- WEBSITE INVENTORY SYNC (Shopify products.json) ---------------------------
def _parse_shopify_products(products):
    """Map Shopify product objects to our inventory dicts."""
    import re as _re2
    out = []
    for p in products:
        title = (p.get("title") or "").strip()
        ptype = (p.get("product_type") or "").strip()
        # size like 10x16 or 24x30x9 from the title
        msize = _re2.search(r"\d+x\d+(?:x\d+)?", title)
        size = msize.group(0) if msize else ""
        # type = title minus the size
        btype = title.replace(size, "").strip(" -") if size else title
        btype = _re2.sub(r"\s+", " ", btype).strip()
        # condition
        cond = "used" if _re2.search(r"\b(used|repo)\b", title, _re2.I) else "new"
        # price + availability from first variant
        variants = p.get("variants") or []
        price = 0.0
        available = False
        if variants:
            try:
                price = float(variants[0].get("price") or 0)
            except (TypeError, ValueError):
                price = 0.0
            available = any(v.get("available") for v in variants)
        # image
        img = ""
        imgs = p.get("images") or []
        if imgs:
            img = imgs[0].get("src", "")
        out.append({
            "name": title,
            "type": btype or ptype or "Building",
            "size": size,
            "condition": cond,
            "price": price,
            "status": "Available" if available else "Sold",
            "image_url": img,
            "notes": f"Synced from website ({p.get('handle','')})",
        })
    return out


@api_bp.route("/sync-website", methods=["POST"])
@login_required
def sync_website():
    """
    Pull live inventory from the dealership's Shopify site (/products.json) and
    REPLACE this dealership's inventory. The site URL is read from settings
    ('website_url') or the POSTed 'url'.
    """
    if not current_user.is_admin:
        return jsonify(error="Admin privileges required."), 403
    import json as _json
    import urllib.request as _url

    did = _did()
    d = request.get_json(silent=True) or {}
    raw = (d.get("url") or Setting.get("website_url", "", did) or "").strip()
    if not raw:
        return jsonify(error="No website URL set. Add your store URL in Settings first."), 400

    # Reduce whatever was entered to the bare host, then build the root domain.
    # This strips any path (e.g. /pages/inventory) that would break the feed URL.
    host = raw
    host = host.replace("https://", "").replace("http://", "")
    host = host.split("/")[0].strip().rstrip("/")
    if not host:
        return jsonify(error="That website URL doesn't look valid. Use something like outlandtrailers.com."), 400

    # candidate roots to try: as given, plus the www/non-www counterpart
    bare = host[4:] if host.startswith("www.") else host
    candidates = [f"https://{host}"]
    alt = f"https://www.{bare}" if not host.startswith("www.") else f"https://{bare}"
    if alt not in candidates:
        candidates.append(alt)

    # save the normalized root for next time
    Setting.set("website_url", candidates[0], did)
    db.session.commit()

    # Browser-like headers help get past basic bot filters. We try each candidate
    # root until one returns JSON with products.
    headers = {
        "User-Agent": ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                       "AppleWebKit/537.36 (KHTML, like Gecko) "
                       "Chrome/124.0 Safari/537.36"),
        "Accept": "application/json, text/plain, */*",
    }
    import time as _time
    data = None
    errors = []
    feed = None
    rate_limited = False
    for root in candidates:
        feed = root + "/products.json?limit=250"
        # up to 3 tries per root, backing off if rate-limited (HTTP 429)
        for attempt in range(3):
            try:
                req = _url.Request(feed, headers=headers)
                with _url.urlopen(req, timeout=20) as resp:
                    data = _json.loads(resp.read().decode("utf-8", "replace"))
                if data.get("products"):
                    break
            except _url.HTTPError as he:
                if he.code == 429:
                    rate_limited = True
                    # honor Retry-After if present, else back off 2s, 4s
                    wait = he.headers.get("Retry-After")
                    try:
                        wait = int(wait)
                    except (TypeError, ValueError):
                        wait = 2 * (attempt + 1)
                    if attempt < 2:
                        _time.sleep(min(wait, 6))
                        continue
                    errors.append(f"{root}: rate limited (429)")
                else:
                    errors.append(f"{root}: HTTP {he.code}")
                data = None
                break
            except Exception as e:
                errors.append(f"{root}: {e.__class__.__name__}")
                data = None
                break
        if data and data.get("products"):
            break

    if data is None:
        if rate_limited:
            return jsonify(
                error=("Your store is rate-limiting automated requests right now "
                       "(HTTP 429). This is Shopify's bot protection, common when "
                       "the request comes from a hosting server. Wait a minute and "
                       "try once more - or use Import .txt, which always works."),
                tried=candidates), 429
        return jsonify(
            error=("Could not reach your store's product feed. This usually means "
                   "the store blocks automated requests, or the URL is wrong. "
                   "Tried: " + "; ".join(errors) + ". You can still use "
                   "Import .txt to load inventory manually."),
            tried=candidates), 502

    products = data.get("products", [])
    if not products:
        return jsonify(error=("Reached the site but it returned no products. "
                              "Make sure the store URL is a Shopify store with "
                              "published products.")), 404

    rows = _parse_shopify_products(products)

    # replace inventory
    Inventory.query.filter(Inventory.dealership_id == did).delete()
    db.session.commit()
    added = 0
    for r in rows:
        db.session.add(Inventory(
            dealership_id=did, name=r["name"], type=r["type"], size=r["size"],
            condition=r["condition"], price=r["price"], status=r["status"],
            image_url=r["image_url"], notes=r["notes"],
        ))
        added += 1
    db.session.commit()
    return jsonify(status="synced", added=added, source=feed)


# -- LEAD EMAIL (logged; real sending needs a mail service configured later) --
@api_bp.route("/leads/<int:lid>/email", methods=["POST"])
@login_required
def log_lead_email(lid):
    """
    Record an email to a lead. Real delivery requires a mail service (e.g.
    SendGrid) which isn't configured yet, so this logs the email as a Message
    (channel 'email') and returns a mailto link the user can open to send now.
    """
    lead = scoped(Lead.query, Lead).filter_by(id=lid).first_or_404()
    d = request.get_json(force=True)
    subject = (d.get("subject") or "").strip()
    body = (d.get("body") or "").strip()
    if not body:
        return jsonify(error="Message body is empty."), 400
    if not lead.email:
        return jsonify(error="This lead has no email address."), 400

    msg = Message(
        dealership_id=_did(), lead_id=lead.id, direction="out",
        from_number="email", to_number=lead.email,
        body=(f"Subject: {subject}\n\n{body}" if subject else body),
        status="logged", read=True,
    )
    db.session.add(msg)
    db.session.commit()

    # Build a mailto link so the user can send via their own mail client now.
    import urllib.parse as _up
    mailto = "mailto:" + lead.email + "?" + _up.urlencode(
        {"subject": subject, "body": body}, quote_via=_up.quote)
    return jsonify(status="logged", message=msg.to_dict(), mailto=mailto)


# -- PDF INVOICE UPLOAD (auto-create sale + customer) -------------------------
def _parse_invoice_pdf(file_stream):
    """
    Extract sale + customer fields from a Stor-Mor / Shed Suite style invoice PDF.
    Returns a dict of parsed fields (best-effort; caller lets user confirm).
    """
    import pdfplumber
    with pdfplumber.open(file_stream) as pdf:
        text = pdf.pages[0].extract_text() or ""

    joined = re.sub(r"\s+", "", text)
    out = {}

    m = re.search(r"Invoice # (\S+)", text)
    out["invoice_no"] = m.group(1) if m else ""

    m = re.search(r"RTO\s*-\s*(\d+)\s*Month", text)
    out["rto_term"] = m.group(1) if m else ""

    # customer name: the two-word name immediately before "Outland" (ship-to col).
    # Restrict to the last two capitalized words to avoid catching "Mor Portable".
    m = re.search(r"([A-Z][a-z]+ [A-Z][a-z]+)\s+Outland", text)
    out["customer_name"] = m.group(1) if m else ""

    # street address (ship-to): number + words, before an '&' or newline
    m = re.search(r"(\d+ [A-Za-z0-9 .]+?)\s+&", text)
    if not m:
        m = re.search(r"\n(\d+ [A-Za-z0-9 .]+)\n", text)
    out["address"] = m.group(1).strip() if m else ""

    # city/state/zip
    m = re.search(r"([A-Za-z]+),\s*(SC|NC|GA|TN|VA)\s*(\d{5})", text)
    if m:
        out["city"], out["state"], out["zip"] = m.group(1), m.group(2), m.group(3)
    else:
        out["city"] = out["state"] = out["zip"] = ""

    # phones - pick the customer's (skip 800 manufacturer & the dealer's own)
    phones = ["(%s) %s-%s" % p for p in re.findall(r"\((\d{3})\)\s*(\d{3})-(\d{4})", text)]
    dealer_phone = "(843) 472-7728"
    cust_phone = next((p for p in phones
                       if not p.startswith("(800)") and p != dealer_phone), "")
    out["phone"] = cust_phone

    # email: rejoin lines that split an email mid-token, then match. We only
    # bridge newlines that fall inside an email (letter/@/dot on both sides) so
    # we don't glue the local part onto the preceding address text.
    bridged = re.sub(r"([\w.@-])\n([\w.@-])", r"\1\2", text)
    m = re.search(r"([a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.(?:com|net|org|edu|co))",
                  bridged)
    email = m.group(1) if m else ""
    if email.endswith(".co"):
        email = email + "m"   # trailing 'm' of .com commonly wraps to next line
    # a single leading capital can bleed in from adjacent text ("Pike E" + email)
    m2 = re.match(r"^[A-Z]([a-z0-9._%+-].*@.*)$", email)
    if m2:
        email = m2.group(1)
    out["email"] = email

    # building line: "<name> (SMQ-...) <W x L>  <qty>  $<price>"
    m = re.search(r"(.+?\(SMQ-[\w-]+\))\s+(\d+\s*x\s*\d+)\s+\d+\s+\$([\d,]+\.\d{2})",
                  text, re.M)
    if m:
        out["building_type"] = re.sub(r"\(SMQ-[\w-]+\)", "", m.group(1)).strip()
        out["size"] = m.group(2).replace(" ", "")
        out["base_price"] = float(m.group(3).replace(",", ""))
    else:
        out["building_type"] = out["size"] = ""
        out["base_price"] = 0.0

    m = re.search(r"Serial Number #(\S+)", text)
    out["serial"] = m.group(1) if m else ""

    # subtotal (preferred sale price - pre-tax)
    m = re.search(r"Subtotal\s+\$([\d,]+\.\d{2})", text)
    out["subtotal"] = float(m.group(1).replace(",", "")) if m else out["base_price"]

    m = re.search(r"(\d{2}/\d{2}/\d{4})", text)
    out["date"] = m.group(1) if m else ""

    m = re.search(r"(New - Off Lot Sale|New - Custom|Used|Repo)", text)
    out["order_type"] = m.group(1) if m else ""

    return out


@api_bp.route("/import-invoice", methods=["POST"])
@login_required
def import_invoice():
    """
    Accept an uploaded invoice PDF, parse it, and create a customer + sale.
    Returns the created records so the UI can show what was added.
    """
    did = _did()
    f = request.files.get("file")
    if not f:
        return jsonify(error="No file uploaded."), 400
    if not f.filename.lower().endswith(".pdf"):
        return jsonify(error="Please upload a PDF invoice."), 400

    try:
        parsed = _parse_invoice_pdf(f.stream)
    except Exception as e:
        return jsonify(error=f"Could not read the PDF: {e}"), 400

    if not parsed.get("customer_name") and not parsed.get("base_price"):
        return jsonify(error="Could not find sale details in this PDF. "
                             "It may be a different invoice layout."), 422

    # find or create the customer
    name = parsed.get("customer_name", "").strip()
    cust = _find_customer(name)
    if not cust and name:
        parts = name.split(" ", 1)
        cust = Customer(
            dealership_id=did, fname=parts[0],
            lname=parts[1] if len(parts) > 1 else "",
            phone=parsed.get("phone", ""), email=parsed.get("email", ""),
            city=parsed.get("city", ""), state=parsed.get("state", ""),
            zip=parsed.get("zip", ""), address=parsed.get("address", ""),
        )
        db.session.add(cust)
        db.session.flush()

    # sale price = subtotal (pre-tax); profit = 10%
    price = parsed.get("subtotal") or parsed.get("base_price") or 0.0
    profit = round(price * 0.10, 2)
    sale = Sale(
        dealership_id=did,
        customer_id=cust.id if cust else None,
        customer_name=name,
        type=parsed.get("building_type", "Building"),
        size=parsed.get("size", ""),
        price=price, profit=profit,
        sale_date=_parse_date(parsed.get("date")) or date.today(),
        status="Confirmed",
        serial=parsed.get("serial", ""),
        notes=f"Imported from invoice {parsed.get('invoice_no','')} "
              f"({parsed.get('order_type','')})".strip(),
    )
    db.session.add(sale)
    db.session.commit()

    return jsonify(status="imported", parsed=parsed,
                   sale=sale.to_dict(),
                   customer=cust.to_dict() if cust else None)


# -- LEAD GENERATOR API -------------------------------------------------------
def _gen_only():
    if not getattr(current_user, "is_generator", False):
        return jsonify(error="Lead generator access only."), 403
    return None


@api_bp.route("/gen/leads", methods=["POST"])
@login_required
def gen_submit_lead():
    guard = _gen_only()
    if guard:
        return guard
    d = request.get_json(force=True)
    name = (d.get("name") or "").strip()
    phone = (d.get("phone") or "").strip()
    if not name or not phone:
        return jsonify(error="Customer name and phone are required."), 400
    lead = Lead(
        dealership_id=current_user.dealership_id,
        generator_id=current_user.id,
        name=name, phone=phone,
        address=d.get("address", ""),
        notes=d.get("notes", ""),
        source=f"Lead Gen: {current_user.username}",
        status="New",
    )
    db.session.add(lead)
    db.session.commit()
    return jsonify(status="submitted", lead=lead.to_dict())


@api_bp.route("/gen/leads", methods=["GET"])
@login_required
def gen_my_leads():
    guard = _gen_only()
    if guard:
        return guard
    leads = Lead.query.filter_by(generator_id=current_user.id)\
        .order_by(Lead.created_at.desc()).all()
    return jsonify([l.to_dict() for l in leads])


@api_bp.route("/gen/commissions", methods=["GET"])
@login_required
def gen_my_commissions():
    guard = _gen_only()
    if guard:
        return guard
    rate = current_user.commission_rate or 1.5
    won = Lead.query.filter_by(generator_id=current_user.id, status="Won").all()
    rows = []
    total = 0.0
    paid_total = 0.0
    pending_total = 0.0
    for l in won:
        # basis = linked sale's price if present, else the recorded subtotal
        basis = 0.0
        if l.sale_id:
            s = db.session.get(Sale, l.sale_id)
            if s:
                basis = s.price
        if not basis:
            basis = l.won_subtotal or 0.0
        commission = round(basis * rate / 100, 2)
        total += commission
        if l.gen_paid:
            paid_total += commission
        else:
            pending_total += commission
        rows.append({
            "lead_id": l.id, "customer": l.name,
            "date": l.created_at.isoformat() if l.created_at else "",
            "subtotal": round(basis, 2), "rate": rate,
            "commission": commission, "paid": l.gen_paid,
        })
    rows.sort(key=lambda r: r["date"], reverse=True)
    return jsonify(rate=rate, rows=rows,
                   total=round(total, 2),
                   paid=round(paid_total, 2),
                   pending=round(pending_total, 2))


@api_bp.route("/gen/dealership", methods=["POST"])
@login_required
def gen_set_dealership():
    guard = _gen_only()
    if guard:
        return guard
    from models import Dealership
    d = request.get_json(force=True)
    did = d.get("dealership_id")
    if did and db.session.get(Dealership, int(did)):
        current_user.dealership_id = int(did)
        db.session.commit()
        return jsonify(status="ok", dealership_id=current_user.dealership_id)
    return jsonify(error="Invalid dealership."), 400


# -- ADMIN: link a Won lead to a sale (realizes generator commission) ---------
@api_bp.route("/leads/<int:lid>/link-sale", methods=["POST"])
@login_required
def link_lead_sale(lid):
    if not current_user.is_admin:
        return jsonify(error="Admin privileges required."), 403
    lead = scoped(Lead.query, Lead).filter_by(id=lid).first_or_404()
    d = request.get_json(force=True)
    sale_id = d.get("sale_id")
    subtotal = d.get("subtotal")
    if sale_id:
        s = scoped(Sale.query, Sale).filter_by(id=int(sale_id)).first()
        if not s:
            return jsonify(error="Sale not found."), 404
        lead.sale_id = s.id
        lead.won_subtotal = s.price
    elif subtotal is not None:
        lead.won_subtotal = _f(subtotal)
        lead.sale_id = None
    lead.status = "Won"
    db.session.commit()
    return jsonify(status="linked", lead=lead.to_dict())


@api_bp.route("/leads/<int:lid>/gen-paid", methods=["POST"])
@login_required
def mark_gen_paid(lid):
    if not current_user.is_admin:
        return jsonify(error="Admin privileges required."), 403
    lead = scoped(Lead.query, Lead).filter_by(id=lid).first_or_404()
    d = request.get_json(force=True)
    lead.gen_paid = bool(d.get("paid", True))
    db.session.commit()
    return jsonify(status="ok", gen_paid=lead.gen_paid)


# -- E-SIGNATURE (self-hosted, no external service) ---------------------------
import base64 as _b64
import secrets as _secrets


@api_bp.route("/esign/create", methods=["POST"])
@login_required
def esign_create():
    """
    Admin uploads a PDF to send for signing. Stores it and returns a public
    signing link (token). No email is sent server-side - the admin copies the
    link and sends it however they like.
    """
    if not current_user.is_admin:
        return jsonify(error="Admin privileges required."), 403
    did = _did()
    f = request.files.get("file")
    if not f:
        return jsonify(error="No PDF uploaded."), 400
    if not f.filename.lower().endswith(".pdf"):
        return jsonify(error="Please upload a PDF."), 400

    raw = f.read()
    if len(raw) > 8 * 1024 * 1024:
        return jsonify(error="PDF is too large (max 8 MB)."), 400
    pdf_b64 = _b64.b64encode(raw).decode("ascii")

    token = _secrets.token_urlsafe(24)
    sr = SignatureRequest(
        dealership_id=did, token=token,
        doc_name=request.form.get("doc_name") or f.filename,
        signer_name=request.form.get("signer_name", ""),
        signer_email=request.form.get("signer_email", ""),
        status="Sent", pdf_b64=pdf_b64,
        created_by=current_user.id,
    )
    db.session.add(sr)
    db.session.commit()
    return jsonify(status="created", request=sr.to_dict(),
                   sign_path=f"/sign/{token}")


@api_bp.route("/esign", methods=["GET"])
@login_required
def esign_list():
    if not current_user.is_admin:
        return jsonify(error="Admin privileges required."), 403
    rows = scoped(SignatureRequest.query, SignatureRequest)\
        .order_by(SignatureRequest.created_at.desc()).all()
    return jsonify([r.to_dict() for r in rows])


@api_bp.route("/esign/notifications", methods=["GET"])
@login_required
def esign_notifications():
    """Signed docs the dealer hasn't acknowledged yet (for the bell icon)."""
    if not current_user.is_admin:
        return jsonify(count=0, items=[])
    rows = scoped(SignatureRequest.query, SignatureRequest)\
        .filter(SignatureRequest.status == "Signed",
                SignatureRequest.read == False).all()  # noqa: E712
    rows.sort(key=lambda r: r.signed_at or r.created_at, reverse=True)
    return jsonify(count=len(rows), items=[r.to_dict() for r in rows])


@api_bp.route("/esign/<int:rid>/read", methods=["POST"])
@login_required
def esign_mark_read(rid):
    if not current_user.is_admin:
        return jsonify(error="Admin privileges required."), 403
    sr = scoped(SignatureRequest.query, SignatureRequest).filter_by(id=rid).first_or_404()
    sr.read = True
    db.session.commit()
    return jsonify(status="ok")


@api_bp.route("/esign/read-all", methods=["POST"])
@login_required
def esign_read_all():
    if not current_user.is_admin:
        return jsonify(error="Admin privileges required."), 403
    for sr in scoped(SignatureRequest.query, SignatureRequest)\
            .filter(SignatureRequest.read == False).all():  # noqa: E712
        sr.read = True
    db.session.commit()
    return jsonify(status="ok")


@api_bp.route("/esign/<int:rid>/download", methods=["GET"])
@login_required
def esign_download(rid):
    if not current_user.is_admin:
        return jsonify(error="Admin privileges required."), 403
    sr = scoped(SignatureRequest.query, SignatureRequest).filter_by(id=rid).first_or_404()
    b64 = sr.signed_b64 or sr.pdf_b64
    if not b64:
        return jsonify(error="No document available."), 404
    raw = _b64.b64decode(b64)
    safe = re.sub(r"[^A-Za-z0-9 ._-]", "", sr.doc_name or "document")
    if not safe.lower().endswith(".pdf"):
        safe += ".pdf"
    tag = "signed-" if sr.signed_b64 else ""
    return Response(raw, mimetype="application/pdf",
                    headers={"Content-Disposition": f'attachment; filename="{tag}{safe}"'})


@api_bp.route("/esign/<int:rid>", methods=["DELETE"])
@login_required
def esign_delete(rid):
    if not current_user.is_admin:
        return jsonify(error="Admin privileges required."), 403
    sr = scoped(SignatureRequest.query, SignatureRequest).filter_by(id=rid).first_or_404()
    db.session.delete(sr)
    db.session.commit()
    return jsonify(deleted=rid)


# ---- PUBLIC signing endpoints (no login; identified by token) ----
@api_bp.route("/sign/<token>/pdf", methods=["GET"])
def sign_get_pdf(token):
    sr = SignatureRequest.query.filter_by(token=token).first_or_404()
    if sr.status == "Sent":
        sr.status = "Viewed"
        sr.viewed_at = datetime.utcnow()
        db.session.commit()
    return jsonify(doc_name=sr.doc_name, signer_name=sr.signer_name,
                   already_signed=bool(sr.signed_b64), pdf_b64=sr.pdf_b64)


@api_bp.route("/sign/<token>/submit", methods=["POST"])
def sign_submit(token):
    sr = SignatureRequest.query.filter_by(token=token).first_or_404()
    if sr.signed_b64:
        return jsonify(error="This document has already been signed."), 409
    d = request.get_json(force=True, silent=True) or {}
    signed = (d.get("pdf_b64") or "").strip()
    # strip a data-url prefix if present
    if "," in signed and signed.startswith("data:"):
        signed = signed.split(",", 1)[1]
    if not signed:
        return jsonify(error="No signed document received."), 400
    # sanity check it decodes
    try:
        _b64.b64decode(signed, validate=True)
    except Exception:
        return jsonify(error="Signed document was not valid."), 400
    sr.signed_b64 = signed
    sr.status = "Signed"
    sr.signed_at = datetime.utcnow()
    sr.read = False
    if d.get("signer_name"):
        sr.signer_name = d["signer_name"][:160]
    db.session.commit()
    return jsonify(status="signed")
