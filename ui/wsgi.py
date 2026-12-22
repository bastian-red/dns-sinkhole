"""WSGI entry point for the container.

The local entry point runs Werkzeug's development server, which ``security.py``
only allows on loopback. A container has to listen on every interface of its own
network namespace, so it runs under gunicorn instead::

    gunicorn --worker-class gthread --workers 1 --threads 100 "ui.wsgi:create()"

One worker on purpose: the session state and the Socket.IO clients live in
this process, and a second worker would hold a different copy of both.
"""

from __future__ import annotations

from flask import Flask

from ui.app import _emitter, _runner, app, socketio


def create() -> Flask:
    """Start the sinkhole (SINK_HOST / SINK_PORT), then hand gunicorn the dashboard."""
    _runner.start()
    socketio.start_background_task(_emitter)
    return app
