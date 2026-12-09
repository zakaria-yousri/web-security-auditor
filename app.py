from pathlib import Path
import sqlite3, json, csv, io
from contextlib import contextmanager
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse, StreamingResponse
from engine import review

BASE = Path(__file__).parent
app = FastAPI(title="Web Security Auditor")


def connect():
    db = sqlite3.connect(BASE / "runs.db")
    db.execute(
        "CREATE TABLE IF NOT EXISTS runs (id INTEGER PRIMARY KEY, created TEXT DEFAULT CURRENT_TIMESTAMP, result TEXT)"
    )
    return db


@contextmanager
def db_session():
    db = connect()
    try:
        yield db
        db.commit()
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()


@app.get("/")
def home():
    return FileResponse(BASE / "index.html")


@app.get("/api/sample")
def sample():
    return json.loads((BASE / "sample.json").read_text())


@app.post("/api/analyze")
def analyze(data: dict):
    try:
        payload = data["records"]
        if len(payload) > 10000:
            raise ValueError("Too many records")
        columns, rows = review(payload)
    except (ValueError, TypeError, KeyError, AttributeError) as e:
        raise HTTPException(400, "Invalid input: " + str(e))
    result = {"columns": columns, "rows": rows}
    with db_session() as db:
        cursor = db.execute(
            "INSERT INTO runs(result) VALUES (?)", (json.dumps(result),)
        )
        result["id"] = cursor.lastrowid
    return result


@app.get("/api/history")
def history():
    with db_session() as db:
        return [
            {"id": i, "created": t}
            for i, t in db.execute(
                "SELECT id,created FROM runs ORDER BY id DESC LIMIT 50"
            )
        ]


@app.get("/api/runs/{run_id}")
def run(run_id: int):
    with db_session() as db:
        row = db.execute("SELECT result FROM runs WHERE id=?", (run_id,)).fetchone()
    if not row:
        raise HTTPException(404, "Run not found")
    return dict(json.loads(row[0]), id=run_id)


@app.get("/api/export/{run_id}")
def export(run_id: int):
    result = run(run_id)
    out = io.StringIO()
    writer = csv.writer(out)

    def safe(v):
        return (
            "'" + v
            if isinstance(v, str) and v.startswith(("=", "+", "-", "@", "\t", "\r"))
            else v
        )

    writer.writerow(result["columns"])
    writer.writerows([[safe(v) for v in row] for row in result["rows"]])
    return StreamingResponse(
        iter([out.getvalue()]),
        media_type="text/csv",
        headers={"Content-Disposition": "attachment; filename=report.csv"},
    )
