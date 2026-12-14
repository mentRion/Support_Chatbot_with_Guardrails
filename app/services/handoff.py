import sqlite3
import uuid
from datetime import datetime, timezone
from app.config import settings

def _connect():
    return sqlite3.connect(settings.database_path)

def init_handoff_db():
    with _connect() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS conversations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                conversation_id TEXT,
                status TEXT NOT NULL,
                duration_ms REAL NOT NULL,
                created_at TEXT NOT NULL
            )
        """)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS handoffs (
                handoff_id TEXT PRIMARY KEY,
                conversation_id TEXT,
                question TEXT NOT NULL,
                summary TEXT,
                reason TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'pending',
                created_at TEXT NOT NULL
            )
        """)
        conn.commit()

def create_handoff(question: str, conversation_id: str | None, summary: str, reason: str) -> str:
    init_handoff_db()
    handoff_id = str(uuid.uuid4())
    created_at = datetime.now(timezone.utc).isoformat()
    with _connect() as conn:
        conn.execute(
            """INSERT INTO handoffs
               (handoff_id, conversation_id, question, summary, reason, status, created_at)
               VALUES (?, ?, ?, ?, ?, 'pending', ?)""",
            (handoff_id, conversation_id, question[:2000], summary[:4000], reason, created_at)
        )
        conn.commit()
    return handoff_id

def list_handoffs(limit: int = 100):
    init_handoff_db()
    with _connect() as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute(
            "SELECT * FROM handoffs ORDER BY created_at DESC LIMIT ?",
            (min(max(limit, 1), 500),)
        ).fetchall()
    return [dict(row) for row in rows]

def update_handoff_status(handoff_id: str, status: str) -> bool:
    if status not in {"pending", "assigned", "resolved"}:
        raise ValueError("Invalid handoff status")
    with _connect() as conn:
        cur = conn.execute(
            "UPDATE handoffs SET status = ? WHERE handoff_id = ?",
            (status, handoff_id)
        )
        conn.commit()
        return cur.rowcount > 0


def record_conversation(conversation_id: str | None, status: str, duration_ms: float):
    init_handoff_db()
    created_at = datetime.now(timezone.utc).isoformat()
    with _connect() as conn:
        conn.execute(
            "INSERT INTO conversations (conversation_id, status, duration_ms, created_at) VALUES (?, ?, ?, ?)",
            (conversation_id, status, max(0.0, float(duration_ms)), created_at)
        )
        conn.commit()

def get_analytics():
    init_handoff_db()
    with _connect() as conn:
        total, avg_ms = conn.execute(
            "SELECT COUNT(*), COALESCE(AVG(duration_ms), 0) FROM conversations"
        ).fetchone()
        handoffs = conn.execute(
            "SELECT COUNT(*) FROM handoffs"
        ).fetchone()[0]
        blocked = conn.execute(
            "SELECT COUNT(*) FROM conversations WHERE status = 'blocked'"
        ).fetchone()[0]
        answered = conn.execute(
            "SELECT COUNT(*) FROM conversations WHERE status = 'answered'"
        ).fetchone()[0]
    return {
        "total_conversations": total,
        "answered_conversations": answered,
        "human_handoffs": handoffs,
        "guardrail_blocks": blocked,
        "handoff_rate_percent": round((handoffs / total * 100), 2) if total else 0.0,
        "average_response_ms": round(avg_ms, 2)
    }
