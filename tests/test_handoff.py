from app.config import settings
from app.services.handoff import create_handoff, list_handoffs, update_handoff_status

def test_handoff_create_and_update(tmp_path, monkeypatch):
    monkeypatch.setattr(settings, "database_path", str(tmp_path / "test.db"))
    handoff_id = create_handoff(
        question="Password reset is not working",
        conversation_id="test-conversation",
        summary="Customer tried the reset process.",
        reason="low_retrieval_confidence"
    )
    records = list_handoffs()
    assert len(records) == 1
    assert records[0]["handoff_id"] == handoff_id
    assert records[0]["status"] == "pending"
    assert update_handoff_status(handoff_id, "assigned") is True
    assert list_handoffs()[0]["status"] == "assigned"
