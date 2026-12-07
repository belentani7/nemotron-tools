"""Comprobador de salud: HTTP, puertos TCP, SSL."""

from __future__ import annotations

import socket
import ssl
from datetime import datetime, timezone
from urllib.request import Request, urlopen
from urllib.error import URLError, HTTPError


def check_http(url, timeout=5.0):
    try:
        req = Request(url, method="GET")
        with urlopen(req, timeout=timeout) as resp:
            return {"url": url, "status": resp.status, "ok": 200 <= resp.status < 300}
    except (URLError, HTTPError, OSError) as exc:
        return {"url": url, "status": None, "ok": False, "error": str(exc)}


def check_port(host, port, timeout=3.0):
    try:
        with socket.create_connection((host, port), timeout=timeout):
            return {"host": host, "port": port, "ok": True}
    except OSError as exc:
        return {"host": host, "port": port, "ok": False, "error": str(exc)}


def check_ssl(host, port=443, timeout=5.0):
    try:
        ctx = ssl.create_default_context()
        with socket.create_connection((host, port), timeout=timeout) as sock:
            with ctx.wrap_socket(sock, server_hostname=host) as ssock:
                cert = ssock.getpeercert()
                not_after = datetime.strptime(cert["notAfter"], "%b %d %H:%M:%S %Y %Z").replace(tzinfo=timezone.utc)
                days = (not_after - datetime.now(timezone.utc)).days
                return {"host": host, "days": days, "ok": days > 0}
    except Exception as exc:
        return {"host": host, "days": None, "ok": False, "error": str(exc)}
