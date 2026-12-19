import sqlite3, uuid
from datetime import datetime, timezone
from pathlib import Path
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from .models import DonationIn, RequestIn, ClaimIn
from .aws_store import sync_records, restore_records, AWS_REGION, DYNAMODB_TABLE

BASE = Path(__file__).resolve().parent.parent
DB_PATH = BASE / "warmthlink.db"
app = FastAPI(title="WarmthLink AI API", version="0.1.0")
app.mount("/static", StaticFiles(directory=str(BASE / "frontend")), name="static")

def now():
    return datetime.now(timezone.utc).isoformat()

def db():
    con = sqlite3.connect(DB_PATH)
    con.row_factory = sqlite3.Row
    return con

def init_db():
    with db() as con:
        con.executescript("""
        CREATE TABLE IF NOT EXISTS donations(
          id TEXT PRIMARY KEY, donor_name TEXT NOT NULL, item_type TEXT NOT NULL,
          quantity INTEGER NOT NULL, location TEXT NOT NULL, contact TEXT,
          remaining_quantity INTEGER NOT NULL DEFAULT 0,
          claimed_quantity INTEGER NOT NULL DEFAULT 0,
          claimed_request_id TEXT,
          status TEXT NOT NULL DEFAULT 'available', created_at TEXT NOT NULL,
          volunteer_name TEXT, claimed_at TEXT, delivered_at TEXT);
        CREATE TABLE IF NOT EXISTS requests(
          id TEXT PRIMARY KEY, shelter_name TEXT NOT NULL, item_type TEXT NOT NULL,
          quantity INTEGER NOT NULL, location TEXT NOT NULL, urgency TEXT NOT NULL,
          notes TEXT, status TEXT NOT NULL DEFAULT 'open', created_at TEXT NOT NULL,
          volunteer_name TEXT, claimed_at TEXT, delivered_at TEXT);
        """)
        columns = {row["name"] for row in con.execute("PRAGMA table_info(donations)")}
        migrations = {
            "remaining_quantity": "INTEGER NOT NULL DEFAULT 0",
            "claimed_quantity": "INTEGER NOT NULL DEFAULT 0",
            "claimed_request_id": "TEXT"
        }
        for column, definition in migrations.items():
            if column not in columns:
                con.execute(f"ALTER TABLE donations ADD COLUMN {column} {definition}")
        con.execute("""
            UPDATE donations
            SET remaining_quantity=quantity
            WHERE remaining_quantity=0 AND status!='delivered'
        """)
init_db()
with db() as con:
    RECOVERY_COUNTS = restore_records(con)

@app.get("/")
def home():
    return FileResponse(BASE / "frontend" / "index.html")

@app.get("/api/health")
def health():
    return {"status": "ok", "storage": "sqlite+dynamodb", "dynamodb_table": DYNAMODB_TABLE, "aws_region": AWS_REGION}

@app.post("/api/donations")
def add_donation(payload: DonationIn):
    x = payload.model_dump()
    rid = str(uuid.uuid4())
    t = now()
    record = {
        "id": rid, **x,
        "remaining_quantity": x["quantity"],
        "claimed_quantity": 0,
        "claimed_request_id": None,
        "status": "available",
        "created_at": t,
        "volunteer_name": None,
        "claimed_at": None,
        "delivered_at": None
    }
    with db() as con:
        con.execute("INSERT INTO donations(id,donor_name,item_type,quantity,location,contact,remaining_quantity,claimed_quantity,status,created_at) VALUES(?,?,?,?,?,?,?,?,?,?)",
          (rid,x["donor_name"],x["item_type"],x["quantity"],x["location"],x["contact"],x["quantity"],0,"available",t))
        sync_records([("donation", record)])
    return record

@app.post("/api/requests")
def add_request(payload: RequestIn):
    x = payload.model_dump()
    rid = str(uuid.uuid4())
    t = now()
    record = {
        "id": rid, **x,
        "status": "open",
        "created_at": t,
        "volunteer_name": None,
        "claimed_at": None,
        "delivered_at": None
    }
    with db() as con:
        con.execute("INSERT INTO requests(id,shelter_name,item_type,quantity,location,urgency,notes,status,created_at) VALUES(?,?,?,?,?,?,?,?,?)",
          (rid,x["shelter_name"],x["item_type"],x["quantity"],x["location"],x["urgency"],x["notes"],"open",t))
        sync_records([("request", record)])
    return record

@app.get("/api/donations")
def donations():
    with db() as con:
        return [dict(x) for x in con.execute("SELECT * FROM donations ORDER BY created_at DESC")]

@app.get("/api/requests")
def requests():
    with db() as con:
        return [dict(x) for x in con.execute("SELECT * FROM requests ORDER BY created_at DESC")]

@app.get("/api/summary")
def summary():
    with db() as con:
        d = con.execute("SELECT COUNT(*) c, COALESCE(SUM(CASE WHEN status='available' THEN remaining_quantity ELSE 0 END),0) q FROM donations").fetchone()
        r = con.execute("SELECT COUNT(*) c FROM requests").fetchone()
        f = con.execute("SELECT COUNT(*) c FROM requests WHERE status='fulfilled'").fetchone()
    return {"donations": d["c"], "requests": r["c"], "available_items": d["q"], "fulfilled": f["c"]}

@app.get("/api/matches")
def matches():
    with db() as con:
        ds = [dict(x) for x in con.execute("SELECT * FROM donations WHERE status='available'")]
        rs = [dict(x) for x in con.execute("SELECT * FROM requests WHERE status='open'")]
    rank = {"critical": 3, "high": 2, "normal": 1}
    found = []
    for r in rs:
        for d in ds:
            if d["item_type"] == r["item_type"]:
                score = rank[r["urgency"]] * 10
                same = d["location"].strip().casefold() == r["location"].strip().casefold()
                if same:
                    score += 5
                found.append({"donation": d, "request": r, "match_score": score,
                  "explanation": "Same item type; " + r["urgency"] + " urgency; " + ("location text matches." if same else "location may need coordination.")})
    return sorted(found, key=lambda x: x["match_score"], reverse=True)

@app.post("/api/claims")
def claim(payload: ClaimIn):
    with db() as con:
        try:
            con.execute("BEGIN IMMEDIATE")
            d = con.execute("SELECT status, remaining_quantity FROM donations WHERE id=?", (payload.donation_id,)).fetchone()
            r = con.execute("SELECT status, quantity FROM requests WHERE id=?", (payload.request_id,)).fetchone()
            if not d or not r:
                raise HTTPException(404, "Donation or request not found.")
            if d["status"] != "available" or r["status"] != "open":
                raise HTTPException(409, "This donation or request has already been claimed. Refresh matches.")
            if d["remaining_quantity"] < r["quantity"]:
                raise HTTPException(409, "This donation does not contain enough items to fulfil the full request.")
            allocated = r["quantity"]
            t = now()
            con.execute("UPDATE donations SET status='claimed',claimed_quantity=?,claimed_request_id=?,volunteer_name=?,claimed_at=? WHERE id=?",
                        (allocated,payload.request_id,payload.volunteer_name,t,payload.donation_id))
            con.execute("UPDATE requests SET status='claimed',volunteer_name=?,claimed_at=? WHERE id=?", (payload.volunteer_name,t,payload.request_id))

            donation_record = dict(con.execute(
                "SELECT * FROM donations WHERE id=?", (payload.donation_id,)
            ).fetchone())
            request_record = dict(con.execute(
                "SELECT * FROM requests WHERE id=?", (payload.request_id,)
            ).fetchone())

            sync_records([
                ("donation", donation_record),
                ("request", request_record)
            ])
            con.commit()
        except Exception:
            con.rollback()
            raise
    return {"donation_id": payload.donation_id, "request_id": payload.request_id,
            "volunteer_name": payload.volunteer_name, "allocated_quantity": allocated,
            "status": "claimed"}

@app.post("/api/deliveries/{donation_id}/{request_id}/complete")
def complete(donation_id: str, request_id: str):
    with db() as con:
        con.execute("BEGIN IMMEDIATE")
        d = con.execute("SELECT status, remaining_quantity, claimed_quantity, claimed_request_id FROM donations WHERE id=?", (donation_id,)).fetchone()
        r = con.execute("SELECT status FROM requests WHERE id=?", (request_id,)).fetchone()
        if not d or not r:
            raise HTTPException(404, "Donation or request not found.")
        if d["status"] != "claimed" or r["status"] != "claimed" or d["claimed_request_id"] != request_id:
            raise HTTPException(409, "This delivery is not actively claimed for that request.")
        t = now()
        remaining = d["remaining_quantity"] - d["claimed_quantity"]
        donation_status = "available" if remaining > 0 else "delivered"
        delivered_at = t if remaining == 0 else None
        con.execute("UPDATE donations SET status=?,remaining_quantity=?,claimed_quantity=0,claimed_request_id=NULL,volunteer_name=NULL,claimed_at=NULL,delivered_at=? WHERE id=?",
                    (donation_status,remaining,delivered_at,donation_id))
        con.execute("UPDATE requests SET status='fulfilled',delivered_at=? WHERE id=?", (t,request_id))

        donation_record = dict(con.execute(
            "SELECT * FROM donations WHERE id=?", (donation_id,)
        ).fetchone())
        request_record = dict(con.execute(
            "SELECT * FROM requests WHERE id=?", (request_id,)
        ).fetchone())

        sync_records([
            ("donation", donation_record),
            ("request", request_record)
        ])
    return {"donation_id": donation_id, "request_id": request_id,
            "status": "delivered", "donation_status": donation_status,
            "remaining_quantity": remaining}
