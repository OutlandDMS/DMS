"""
Main page routes. All data views are scoped to the current user's dealership.
A superadmin (no dealership) is redirected to the Dealerships management page.
"""
from datetime import date
from collections import defaultdict

from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user

from extensions import db
from models import Sale, Quote, Customer, Rep, Inventory, Setting
from scoping import current_dealership_id, scoped

main_bp = Blueprint("main", __name__)


# Lead generators get a locked-down 4-tab experience. Keep them out of every
# other page by redirecting to their Submit page.
_GEN_ALLOWED = {
    "main.gen_submit", "main.gen_leads", "main.gen_commissions",
    "main.gen_settings", "auth.logout", "static",
}


@main_bp.before_request
def _restrict_generators():
    if current_user.is_authenticated and getattr(current_user, "is_generator", False):
        if request.endpoint not in _GEN_ALLOWED:
            return redirect(url_for("main.gen_submit"))


def _superadmin_redirect():
    """Superadmins have no sales data; send them to dealership management."""
    if current_user.is_superadmin:
        return redirect(url_for("auth.dealerships"))
    return None


@main_bp.route("/dashboard")
@login_required
def dashboard():
    r = _superadmin_redirect()
    if r:
        return r
    sales = scoped(Sale.query, Sale).filter(Sale.status != "Cancelled").all()
    total_rev = sum(s.price for s in sales)
    total_profit = sum(s.profit for s in sales)
    margin = round(total_profit / total_rev * 100, 1) if total_rev else 0
    avg_sale = round(total_rev / len(sales)) if sales else 0
    open_quotes = scoped(Quote.query, Quote).filter_by(status="Open").count()

    by_type = defaultdict(lambda: {"count": 0, "revenue": 0.0, "profit": 0.0})
    for s in sales:
        by_type[s.type]["count"] += 1
        by_type[s.type]["revenue"] += s.price
        by_type[s.type]["profit"] += s.profit

    rep_totals = defaultdict(float)
    for s in sales:
        if s.rep_name:
            rep_totals[s.rep_name] += s.price
    top_reps = sorted(rep_totals.items(), key=lambda x: -x[1])[:5]

    recent = scoped(Sale.query, Sale).order_by(Sale.sale_date.desc()).limit(6).all()
    open_q = scoped(Quote.query, Quote).filter_by(status="Open").limit(5).all()

    return render_template(
        "dashboard.html",
        total_rev=total_rev, total_profit=total_profit, margin=margin,
        avg_sale=avg_sale, open_quotes=open_quotes, sales_count=len(sales),
        by_type=dict(by_type), total_rev_for_bars=total_rev,
        top_reps=top_reps, recent=recent, open_q=open_q,
    )


@main_bp.route("/sales")
@login_required
def sales():
    if current_user.is_superadmin:
        return redirect(url_for("auth.dealerships"))
    reps = scoped(Rep.query, Rep).order_by(Rep.fname).all()
    customers = scoped(Customer.query, Customer).order_by(Customer.fname).all()
    return render_template("sales.html", reps=reps, customers=customers)


@main_bp.route("/quotes")
@login_required
def quotes():
    if current_user.is_superadmin:
        return redirect(url_for("auth.dealerships"))
    reps = scoped(Rep.query, Rep).order_by(Rep.fname).all()
    customers = scoped(Customer.query, Customer).order_by(Customer.fname).all()
    return render_template("quotes.html", reps=reps, customers=customers)


@main_bp.route("/invoices")
@login_required
def invoices():
    if current_user.is_superadmin:
        return redirect(url_for("auth.dealerships"))
    all_sales = scoped(Sale.query, Sale).order_by(Sale.sale_date.desc()).all()
    return render_template("invoices.html", sales=all_sales)


@main_bp.route("/invoices/<int:sale_id>")
@login_required
def invoice_detail(sale_id):
    sale = scoped(Sale.query, Sale).filter_by(id=sale_id).first_or_404()
    did = current_dealership_id()
    settings = {
        "name": Setting.get("dealership_name", "Outland DMS", did),
        "phone": Setting.get("phone", "", did),
        "email": Setting.get("email", "", did),
        "address": Setting.get("address", "", did),
        "prefix": Setting.get("invoice_prefix", "OL", did),
    }
    return render_template("invoice_print.html", sale=sale, settings=settings)


@main_bp.route("/quotes/<int:quote_id>/print")
@login_required
def quote_print(quote_id):
    quote = scoped(Quote.query, Quote).filter_by(id=quote_id).first_or_404()
    did = current_dealership_id()
    settings = {
        "name": Setting.get("dealership_name", "Outland DMS", did),
        "phone": Setting.get("phone", "", did),
        "email": Setting.get("email", "", did),
        "address": Setting.get("address", "", did),
        "prefix": Setting.get("invoice_prefix", "OL", did),
    }
    return render_template("quote_print.html", quote=quote, settings=settings)


@main_bp.route("/commissions/print")
@login_required
def commission_print():
    from datetime import date as _date
    did = current_dealership_id()
    rep_name = request.args.get("rep", "")
    base = float(request.args.get("base", 10) or 10)
    threshold = float(request.args.get("threshold", 50000) or 50000)
    bonus = float(request.args.get("bonus", 12) or 12)
    period = request.args.get("period", "all")
    today = _date.today()

    def period_filter(sales):
        if period == "year":
            return [s for s in sales if s.sale_date and s.sale_date.year == today.year]
        if period == "month":
            return [s for s in sales if s.sale_date
                    and s.sale_date.year == today.year
                    and s.sale_date.month == today.month]
        return sales

    settings = {
        "name": Setting.get("dealership_name", "Outland DMS", did),
        "phone": Setting.get("phone", "", did),
        "email": Setting.get("email", "", did),
        "address": Setting.get("address", "", did),
    }

    period_label = {"all": "All time", "year": str(today.year),
                    "month": today.strftime("%B %Y")}.get(period, "All time")

    if rep_name == "__DEALER__":
        # Dealer statement: dealer's 10% cut on all sales minus rep commissions
        all_sales = period_filter(
            scoped(Sale.query, Sale).filter(Sale.status != "Cancelled").all())
        gross_rev = sum(s.price for s in all_sales)
        dealer_cut = sum(s.profit for s in all_sales)  # dealership's profit (10%)

        # sum rep commissions
        reps = scoped(Rep.query, Rep).all()
        rep_rows = []
        total_rep_comm = 0.0
        for r in reps:
            rsales = period_filter([s for s in r.sales if s.status != "Cancelled"])
            rev = sum(s.price for s in rsales)
            base_c = min(rev, threshold) * base / 100
            bonus_c = max(0, rev - threshold) * bonus / 100
            comm = base_c + bonus_c
            if comm > 0:
                rep_rows.append({"name": r.full_name, "revenue": rev, "commission": comm})
                total_rep_comm += comm

        return render_template(
            "commission_print.html", is_dealer=True, settings=settings,
            period_label=period_label, gross_rev=gross_rev, dealer_cut=dealer_cut,
            rep_rows=rep_rows, total_rep_comm=total_rep_comm,
            net=dealer_cut - total_rep_comm,
        )

    # Individual rep statement
    rep = None
    for r in scoped(Rep.query, Rep).all():
        if r.full_name == rep_name:
            rep = r
            break
    if not rep:
        return "Rep not found", 404
    rsales = period_filter([s for s in rep.sales if s.status != "Cancelled"])
    rev = sum(s.price for s in rsales)
    base_c = min(rev, threshold) * base / 100
    bonus_c = max(0, rev - threshold) * bonus / 100
    commission = base_c + bonus_c

    return render_template(
        "commission_print.html", is_dealer=False, settings=settings,
        period_label=period_label, rep=rep, sales=rsales, revenue=rev,
        base=base, bonus=bonus, threshold=threshold,
        commission=commission,
    )


@main_bp.route("/inventory")
@login_required
def inventory():
    if current_user.is_superadmin:
        return redirect(url_for("auth.dealerships"))
    return render_template("inventory.html")


@main_bp.route("/customers")
@login_required
def customers():
    if current_user.is_superadmin:
        return redirect(url_for("auth.dealerships"))
    return render_template("customers.html")


@main_bp.route("/reps")
@login_required
def reps():
    if current_user.is_superadmin:
        return redirect(url_for("auth.dealerships"))
    return render_template("reps.html")


@main_bp.route("/reports")
@login_required
def reports():
    if current_user.is_superadmin:
        return redirect(url_for("auth.dealerships"))

    from datetime import timedelta
    today = date.today()
    period = request.args.get("period", "all")
    month_param = request.args.get("month", "")  # YYYY-MM

    all_sales = scoped(Sale.query, Sale).filter(Sale.status != "Cancelled").all()

    def first_of_month(y, m):
        return date(y, m, 1)

    # determine date window
    start = end = None
    label = "All time"
    if month_param:
        try:
            y, m = map(int, month_param.split("-"))
            start = first_of_month(y, m)
            end = first_of_month(y + (m // 12), (m % 12) + 1)
            label = start.strftime("%B %Y")
        except (ValueError, TypeError):
            start = end = None
    elif period == "this_month":
        start = first_of_month(today.year, today.month)
        end = today + timedelta(days=1)
        label = "This month"
    elif period == "last_month":
        lm_year = today.year if today.month > 1 else today.year - 1
        lm_month = today.month - 1 or 12
        start = first_of_month(lm_year, lm_month)
        end = first_of_month(today.year, today.month)
        label = "Last month"
    elif period == "last_90":
        start = today - timedelta(days=90)
        end = today + timedelta(days=1)
        label = "Last 90 days"

    if start and end:
        sales = [s for s in all_sales if s.sale_date and start <= s.sale_date < end]
    else:
        sales = all_sales

    total_rev = sum(s.price for s in sales)
    total_profit = sum(s.profit for s in sales)

    by_type = defaultdict(lambda: {"revenue": 0.0, "profit": 0.0, "count": 0})
    for s in sales:
        by_type[s.type]["revenue"] += s.price
        by_type[s.type]["profit"] += s.profit
        by_type[s.type]["count"] += 1

    monthly = defaultdict(float)
    for s in sales:
        if s.sale_date:
            monthly[s.sale_date.strftime("%Y-%m")] += s.price
    monthly_sorted = sorted(monthly.items())[-6:]

    # month options for the dropdown (last 12 months)
    month_options = []
    for i in range(12):
        mm = today.month - i
        yy = today.year
        while mm <= 0:
            mm += 12
            yy -= 1
        month_options.append(date(yy, mm, 1).strftime("%Y-%m"))

    return render_template(
        "reports.html",
        total_rev=total_rev, total_profit=total_profit,
        sales_count=len(sales),
        avg_sale=round(total_rev / len(sales)) if sales else 0,
        by_type=dict(by_type), monthly=monthly_sorted,
        period=period, period_label=label, month_param=month_param,
        month_options=month_options,
    )


@main_bp.route("/leads")
@login_required
def leads():
    if current_user.is_superadmin:
        return redirect(url_for("auth.dealerships"))
    return render_template("leads.html")


@main_bp.route("/marketing")
@login_required
def marketing():
    if current_user.is_superadmin:
        return redirect(url_for("auth.dealerships"))
    return render_template("marketing.html")


@main_bp.route("/commissions")
@login_required
def commissions():
    if current_user.is_superadmin:
        return redirect(url_for("auth.dealerships"))
    return render_template("commissions.html")


@main_bp.route("/analytics")
@login_required
def analytics_page():
    if current_user.is_superadmin:
        return redirect(url_for("auth.dealerships"))
    return render_template("analytics.html")


@main_bp.route("/pdf-editor")
@login_required
def pdf_editor():
    return render_template("pdf_editor.html")


@main_bp.route("/signatures")
@login_required
def signatures():
    if current_user.is_superadmin:
        return redirect(url_for("auth.dealerships"))
    return render_template("signatures.html")


# PUBLIC signing page - no login, reached via the emailed token link
@main_bp.route("/sign/<token>")
def sign_document(token):
    from models import SignatureRequest
    sr = SignatureRequest.query.filter_by(token=token).first()
    if not sr:
        return render_template("sign_notfound.html"), 404
    return render_template("sign_document.html", token=token,
                           doc_name=sr.doc_name, signer_name=sr.signer_name,
                           already_signed=bool(sr.signed_b64))


@main_bp.route("/settings")
@login_required
def settings():
    if current_user.is_superadmin:
        return redirect(url_for("auth.dealerships"))
    did = current_dealership_id()
    s = {
        "name": Setting.get("dealership_name", "Outland DMS", did),
        "phone": Setting.get("phone", "", did),
        "email": Setting.get("email", "", did),
        "address": Setting.get("address", "", did),
        "prefix": Setting.get("invoice_prefix", "OL", did),
        "commission_rate": Setting.get("commission_rate", "10", did),
        "sms_number": Setting.get("sms_number", "", did),
        "dealer_state": Setting.get("dealer_state", "", did),
        "website_url": Setting.get("website_url", "", did),
    }
    return render_template("settings.html", s=s)


@main_bp.route("/settings/save", methods=["POST"])
@login_required
def save_settings():
    did = current_dealership_id()
    Setting.set("dealership_name", request.form.get("name", "Outland DMS"), did)
    Setting.set("phone", request.form.get("phone", ""), did)
    Setting.set("email", request.form.get("email", ""), did)
    Setting.set("address", request.form.get("address", ""), did)
    Setting.set("invoice_prefix", request.form.get("prefix", "OL"), did)
    Setting.set("commission_rate", request.form.get("commission_rate", "10"), did)
    Setting.set("sms_number", request.form.get("sms_number", ""), did)
    Setting.set("dealer_state", request.form.get("dealer_state", ""), did)
    Setting.set("website_url", request.form.get("website_url", ""), did)
    db.session.commit()
    flash("Settings saved.", "success")
    return redirect(url_for("main.settings"))


# -- TWILIO INCOMING SMS WEBHOOK (public - Twilio posts here) -----------------
@main_bp.route("/api/sms/incoming", methods=["POST"])
def sms_incoming():
    """
    Twilio posts inbound SMS here. We match the sender to a lead (or create one),
    store the message, and return empty TwiML so Twilio doesn't auto-reply.
    Configure this URL as the 'A message comes in' webhook on your Twilio number.
    """
    from models import Lead, Message, Dealership, Setting
    from flask import Response as _Resp

    from_number = request.form.get("From", "")
    to_number = request.form.get("To", "")
    body = request.form.get("Body", "")
    sid = request.form.get("MessageSid", "")

    def digits(n):
        return "".join(c for c in (n or "") if c.isdigit())

    # Determine which dealership owns this 'To' number.
    did = None
    to_d = digits(to_number)
    for s in Setting.query.filter_by(key="sms_number").all():
        if digits(s.value) and digits(s.value)[-10:] == to_d[-10:]:
            did = s.dealership_id
            break
    if did is None:
        # fall back to the first dealership if only one exists
        deals = Dealership.query.all()
        if len(deals) == 1:
            did = deals[0].id

    # Match an existing lead by phone, else auto-create one.
    lead = None
    if did is not None:
        fd = digits(from_number)
        for l in Lead.query.filter_by(dealership_id=did).all():
            if digits(l.phone) and digits(l.phone)[-10:] == fd[-10:]:
                lead = l
                break
        if lead is None:
            lead = Lead(dealership_id=did, name=from_number, phone=from_number,
                        status="New", source="SMS",
                        notes="Auto-created from inbound text.")
            db.session.add(lead)
            db.session.flush()

    msg = Message(
        dealership_id=did, lead_id=lead.id if lead else None,
        direction="in", from_number=from_number, to_number=to_number,
        body=body, status="received", twilio_sid=sid, read=False,
    )
    db.session.add(msg)
    db.session.commit()

    # Empty TwiML response (no auto-reply)
    return _Resp('<?xml version="1.0" encoding="UTF-8"?><Response></Response>',
                 mimetype="text/xml")


# -- LEAD GENERATOR PAGES -----------------------------------------------------
@main_bp.route("/gen")
@main_bp.route("/gen/submit")
@login_required
def gen_submit():
    if not current_user.is_generator:
        return redirect(url_for("main.dashboard"))
    from models import Dealership
    my = db.session.get(Dealership, current_user.dealership_id) if current_user.dealership_id else None
    return render_template("gen_submit.html", my_dealership=my)


@main_bp.route("/gen/leads")
@login_required
def gen_leads():
    if not current_user.is_generator:
        return redirect(url_for("main.dashboard"))
    return render_template("gen_leads.html")


@main_bp.route("/gen/commissions")
@login_required
def gen_commissions():
    if not current_user.is_generator:
        return redirect(url_for("main.dashboard"))
    return render_template("gen_commissions.html", rate=current_user.commission_rate)


@main_bp.route("/gen/settings")
@login_required
def gen_settings():
    if not current_user.is_generator:
        return redirect(url_for("main.dashboard"))
    from models import Dealership
    dealerships = Dealership.query.order_by(Dealership.name).all()
    return render_template("gen_settings.html", dealerships=dealerships)
