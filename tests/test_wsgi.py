"""The container entry point: gunicorn calls ``create()`` and serves what it returns."""

import ui.app as dashboard
from ui.wsgi import create


def test_create_starts_the_sinkhole_and_the_emitter(monkeypatch):
    calls = []
    monkeypatch.setattr(dashboard._runner, "start", lambda: calls.append("sinkhole"))
    monkeypatch.setattr(
        dashboard.socketio, "start_background_task", lambda task: calls.append(task)
    )
    app = create()
    assert calls == ["sinkhole", dashboard._emitter]
    assert app is dashboard.app
    assert app.test_client().get("/").status_code == 200
