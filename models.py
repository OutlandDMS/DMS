"""
Database models for Outland DMS (multi-dealership).

Role tiers:
  - superadmin : you. Can create dealerships and dealership admin accounts.
                 Sees a Dealerships tab. Not tied to one dealership.
  - admin      : a dealership's admin. Can create staff/admin users for THEIR
                 dealership only. Sees only their dealership's data.
  - staff      : normal user for one dealership. No user management.

Every data row (customer, rep, inventory, sale, quote) carries a dealership_id
so dealerships never see each other's data.
"""
from datetime import datetime, date
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from extensions import db


class Dealership(db.Model):
    __tablename__ = "dealerships"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(160), nullable=False)
    phone = db.Column(db.String(40), default="")
    email = db.Column(db.String(180), default="")
    address = db.Column(db.String(255), default="")
    invoice_prefix = db.Column(db.String(8), default="OL")
    commission_rate = db.Column(db.Float, default=10.0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    users = db.relationship("User", backref="dealership", lazy=True)

    def to_dict(self):
        return {
            "id": self.id, "name": self.name, "phone": self.phone,
            "email": self.email, "address": self.address,
            "invoice_prefix": self.invoice_prefix,
            "commission_rate": self.commission_rate,
            "user_count": len(self.users),
        }


class User(UserMixin, db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False, index=True)
    email = db.Column(db.String(180), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), default="staff")  # superadmin / admin / staff / generator
    dealership_id = db.Column(db.Integer, db.ForeignKey("dealerships.id"), nullable=True)
    commission_rate = db.Column(db.Float, default=1.5)  # lead-generator commission %
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def set_password(self, raw):
        self.password_hash = generate_password_hash(raw)

    def check_password(self, raw):
        return check_password_hash(self.password_hash, raw)

    @property
    def is_admin(self):
        # admins and superadmins both get admin-level UI
        return self.role in ("admin", "superadmin")

    @property
    def is_superadmin(self):
        return self.role == "superadmin"

    @property
    def is_generator(self):
        return self.role == "generator"

    def __repr__(self):
        return f"<User {self.username}>"


class Customer(db.Model):
    __tablename__ = "customers"

    id = db.Column(db.Integer, primary_key=True)
    dealership_id = db.Column(db.Integer, db.ForeignKey("dealerships.id"), index=True)
    fname = db.Column(db.String(80), nullable=False)
    lname = db.Column(db.String(80), default="")
    phone = db.Column(db.String(40), default="")
    email = db.Column(db.String(180), default="")
    city = db.Column(db.String(120), default="")
    state = db.Column(db.String(40), default="")
    zip = db.Column(db.String(20), default="")
    address = db.Column(db.String(255), default="")
    lat = db.Column(db.Float, nullable=True)
    lng = db.Column(db.Float, nullable=True)
    dl = db.Column(db.String(80), default="")
    notes = db.Column(db.Text, default="")
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    sales = db.relationship("Sale", backref="customer", lazy=True)

    @property
    def full_name(self):
        return f"{self.fname} {self.lname}".strip()

    @property
    def lifetime_value(self):
        return sum(s.price for s in self.sales)

    def to_dict(self):
        return {
            "id": self.id, "fname": self.fname, "lname": self.lname,
            "phone": self.phone, "email": self.email, "city": self.city,
            "state": self.state, "zip": self.zip, "address": self.address,
            "lat": self.lat, "lng": self.lng,
            "dl": self.dl, "notes": self.notes,
            "full_name": self.full_name,
            "purchases": len(self.sales),
            "lifetime_value": self.lifetime_value,
        }


class Rep(db.Model):
    __tablename__ = "reps"

    id = db.Column(db.Integer, primary_key=True)
    dealership_id = db.Column(db.Integer, db.ForeignKey("dealerships.id"), index=True)
    fname = db.Column(db.String(80), nullable=False)
    lname = db.Column(db.String(80), default="")
    phone = db.Column(db.String(40), default="")
    email = db.Column(db.String(180), default="")
    rate = db.Column(db.Float, default=10.0)
    hiredate = db.Column(db.Date, nullable=True)

    sales = db.relationship("Sale", backref="rep", lazy=True)

    @property
    def full_name(self):
        return f"{self.fname} {self.lname}".strip()

    def to_dict(self):
        return {
            "id": self.id, "fname": self.fname, "lname": self.lname,
            "phone": self.phone, "email": self.email, "rate": self.rate,
            "hiredate": self.hiredate.isoformat() if self.hiredate else "",
            "full_name": self.full_name,
        }


class Inventory(db.Model):
    __tablename__ = "inventory"

    id = db.Column(db.Integer, primary_key=True)
    dealership_id = db.Column(db.Integer, db.ForeignKey("dealerships.id"), index=True)
    name = db.Column(db.String(200), default="")
    type = db.Column(db.String(80), default="Barn")
    size = db.Column(db.String(40), default="")
    condition = db.Column(db.String(20), default="new")
    roof = db.Column(db.String(80), default="")
    siding = db.Column(db.String(80), default="")
    trim = db.Column(db.String(120), default="")
    rto_60 = db.Column(db.Float, default=0.0)   # 60-month downpayment
    rto_48 = db.Column(db.Float, default=0.0)   # 48-month downpayment
    rto_36 = db.Column(db.Float, default=0.0)   # 36-month downpayment
    price = db.Column(db.Float, default=0.0)
    datebuilt = db.Column(db.Date, nullable=True)
    status = db.Column(db.String(40), default="Available")
    image_url = db.Column(db.String(500), default="")
    notes = db.Column(db.Text, default="")

    def to_dict(self):
        return {
            "id": self.id, "name": self.name, "type": self.type,
            "size": self.size, "condition": self.condition, "roof": self.roof,
            "siding": self.siding, "trim": self.trim,
            "rto_60": self.rto_60, "rto_48": self.rto_48, "rto_36": self.rto_36,
            "price": self.price,
            "datebuilt": self.datebuilt.isoformat() if self.datebuilt else "",
            "status": self.status, "image_url": self.image_url, "notes": self.notes,
        }


class Sale(db.Model):
    __tablename__ = "sales"

    id = db.Column(db.Integer, primary_key=True)
    dealership_id = db.Column(db.Integer, db.ForeignKey("dealerships.id"), index=True)
    customer_id = db.Column(db.Integer, db.ForeignKey("customers.id"), nullable=True)
    customer_name = db.Column(db.String(160), default="")
    category = db.Column(db.String(20), default="Shed")  # 'Shed' or 'Steel'
    type = db.Column(db.String(80), default="Barn")
    size = db.Column(db.String(40), default="")
    height = db.Column(db.String(40), default="")        # steel: leg/wall height
    price = db.Column(db.Float, default=0.0)
    deposit = db.Column(db.Float, default=0.0)           # steel: down payment
    profit = db.Column(db.Float, default=0.0)
    sale_date = db.Column(db.Date, default=date.today)
    rep_id = db.Column(db.Integer, db.ForeignKey("reps.id"), nullable=True)
    rep_name = db.Column(db.String(160), default="")
    status = db.Column(db.String(40), default="Pending")
    serial = db.Column(db.String(120), default="")
    notes = db.Column(db.Text, default="")
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    @property
    def margin(self):
        return round((self.profit / self.price) * 100, 1) if self.price else 0.0

    def to_dict(self):
        return {
            "id": self.id,
            "customer_id": self.customer_id,
            "customer": self.customer_name or (self.customer.full_name if self.customer else ""),
            "category": self.category or "Shed",
            "type": self.type, "size": self.size, "height": self.height,
            "price": self.price, "deposit": self.deposit,
            "profit": self.profit, "margin": self.margin,
            "date": self.sale_date.isoformat() if self.sale_date else "",
            "rep_id": self.rep_id,
            "rep": self.rep_name or (self.rep.full_name if self.rep else ""),
            "status": self.status, "serial": self.serial, "notes": self.notes,
        }


class Quote(db.Model):
    __tablename__ = "quotes"

    id = db.Column(db.Integer, primary_key=True)
    dealership_id = db.Column(db.Integer, db.ForeignKey("dealerships.id"), index=True)
    customer = db.Column(db.String(160), default="")
    type = db.Column(db.String(80), default="Barn")
    size = db.Column(db.String(40), default="")
    price = db.Column(db.Float, default=0.0)
    cost = db.Column(db.Float, default=0.0)
    profit = db.Column(db.Float, default=0.0)
    margin = db.Column(db.String(20), default="0")
    rep = db.Column(db.String(160), default="")
    quote_date = db.Column(db.Date, default=date.today)
    status = db.Column(db.String(40), default="Open")
    notes = db.Column(db.Text, default="")

    def to_dict(self):
        return {
            "id": self.id, "customer": self.customer, "type": self.type,
            "size": self.size, "price": self.price, "cost": self.cost,
            "profit": self.profit, "margin": self.margin, "rep": self.rep,
            "date": self.quote_date.isoformat() if self.quote_date else "",
            "status": self.status, "notes": self.notes,
        }


class Lead(db.Model):
    __tablename__ = "leads"

    id = db.Column(db.Integer, primary_key=True)
    dealership_id = db.Column(db.Integer, db.ForeignKey("dealerships.id"), index=True)
    name = db.Column(db.String(160), default="")
    phone = db.Column(db.String(40), default="")
    email = db.Column(db.String(180), default="")
    city = db.Column(db.String(120), default="")
    state = db.Column(db.String(40), default="")
    zip = db.Column(db.String(20), default="")
    address = db.Column(db.String(300), default="")
    # what they want
    interest_type = db.Column(db.String(80), default="")   # barn style they want
    interest_size = db.Column(db.String(40), default="")
    budget = db.Column(db.Float, default=0.0)
    source = db.Column(db.String(80), default="")          # FB Marketplace, walk-in, etc.
    status = db.Column(db.String(40), default="New")       # New/Contacted/Hot/Follow Up/Won/Lost
    followup_date = db.Column(db.Date, nullable=True)
    notes = db.Column(db.Text, default="")
    # lead-generator linkage
    generator_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=True, index=True)
    sale_id = db.Column(db.Integer, db.ForeignKey("sales.id"), nullable=True)
    won_subtotal = db.Column(db.Float, default=0.0)   # sale subtotal used for gen commission
    gen_paid = db.Column(db.Boolean, default=False)   # has the generator been paid for this
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def to_dict(self):
        gen = None
        if self.generator_id:
            from models import User as _U
            u = db.session.get(_U, self.generator_id)
            gen = u.username if u else None
        return {
            "id": self.id, "name": self.name, "phone": self.phone,
            "email": self.email, "city": self.city, "state": self.state,
            "zip": self.zip, "address": self.address,
            "interest_type": self.interest_type,
            "interest_size": self.interest_size, "budget": self.budget,
            "source": self.source, "status": self.status,
            "followup_date": self.followup_date.isoformat() if self.followup_date else "",
            "notes": self.notes,
            "generator_id": self.generator_id, "generator": gen,
            "sale_id": self.sale_id, "won_subtotal": self.won_subtotal,
            "gen_paid": self.gen_paid,
            "created_at": self.created_at.isoformat() if self.created_at else "",
        }


class Message(db.Model):
    __tablename__ = "messages"

    id = db.Column(db.Integer, primary_key=True)
    dealership_id = db.Column(db.Integer, db.ForeignKey("dealerships.id"), index=True)
    lead_id = db.Column(db.Integer, db.ForeignKey("leads.id"), nullable=True, index=True)
    direction = db.Column(db.String(10), default="out")  # 'in' or 'out'
    from_number = db.Column(db.String(40), default="")
    to_number = db.Column(db.String(40), default="")
    body = db.Column(db.Text, default="")
    status = db.Column(db.String(40), default="")          # queued/sent/delivered/received
    twilio_sid = db.Column(db.String(80), default="")
    read = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            "id": self.id, "lead_id": self.lead_id, "direction": self.direction,
            "from_number": self.from_number, "to_number": self.to_number,
            "body": self.body, "status": self.status, "read": self.read,
            "created_at": self.created_at.isoformat() if self.created_at else "",
        }


class Setting(db.Model):
    """Per-dealership settings, keyed by (dealership_id, key)."""
    __tablename__ = "settings"

    id = db.Column(db.Integer, primary_key=True)
    dealership_id = db.Column(db.Integer, db.ForeignKey("dealerships.id"), index=True, nullable=True)
    key = db.Column(db.String(80), nullable=False)
    value = db.Column(db.Text, default="")

    @staticmethod
    def get(key, default="", dealership_id=None):
        row = Setting.query.filter_by(key=key, dealership_id=dealership_id).first()
        return row.value if row else default

    @staticmethod
    def set(key, value, dealership_id=None):
        row = Setting.query.filter_by(key=key, dealership_id=dealership_id).first()
        if row:
            row.value = str(value)
        else:
            db.session.add(Setting(key=key, value=str(value), dealership_id=dealership_id))


class SignatureRequest(db.Model):
    """
    A document sent to a customer for e-signature. The PDF bytes are stored as
    base64 text (keeps the repo/DB ASCII-clean and needs no file storage). A
    random token gives the customer a public signing link; no login required.
    """
    __tablename__ = "signature_requests"

    id = db.Column(db.Integer, primary_key=True)
    dealership_id = db.Column(db.Integer, db.ForeignKey("dealerships.id"), index=True)
    token = db.Column(db.String(64), unique=True, index=True)   # public signing link
    doc_name = db.Column(db.String(255), default="Document")
    signer_name = db.Column(db.String(160), default="")
    signer_email = db.Column(db.String(180), default="")
    status = db.Column(db.String(20), default="Sent")   # Sent / Viewed / Signed
    pdf_b64 = db.Column(db.Text, default="")            # original PDF (base64)
    signed_b64 = db.Column(db.Text, default="")         # signed PDF (base64)
    created_by = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=True)
    read = db.Column(db.Boolean, default=False)          # notification seen by dealer
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    signed_at = db.Column(db.DateTime, nullable=True)
    viewed_at = db.Column(db.DateTime, nullable=True)

    def to_dict(self, include_pdf=False):
        d = {
            "id": self.id, "token": self.token, "doc_name": self.doc_name,
            "signer_name": self.signer_name, "signer_email": self.signer_email,
            "status": self.status, "read": self.read,
            "has_signed": bool(self.signed_b64),
            "created_at": self.created_at.isoformat() if self.created_at else "",
            "signed_at": self.signed_at.isoformat() if self.signed_at else "",
        }
        if include_pdf:
            d["pdf_b64"] = self.pdf_b64
        return d
