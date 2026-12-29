#!/usr/bin/env python3
"""Dependency-free governance checks for CDS V3 international source."""
from pathlib import Path
import re
import xml.etree.ElementTree as ET

root = Path(__file__).resolve().parents[1]
required = ["AGENTS.md", "AGENT_SKILLS_INDEX.md", "AGENT_HANDOFF_LOG.md", "COPILOT_PROMPT.md", "HANDOVER.md"]
for name in required:
    if not (root / name).is_file():
        raise SystemExit(f"missing required agent file: {name}")

log = (root / "AGENT_HANDOFF_LOG.md").read_text(encoding="utf-8")
if not log.startswith("# Caramel Digital Studio V3 — Agent Handoff Log"):
    raise SystemExit("handoff log title missing")
if "append-only" not in log or "agent_start" not in log or "agent_end" not in log:
    raise SystemExit("handoff log operating rules missing")
if len(log.splitlines()) < 35:
    raise SystemExit("handoff log unexpectedly short")
try:
    previous = __import__("subprocess").check_output(["git", "show", "HEAD^:AGENT_HANDOFF_LOG.md"], cwd=root, text=True, stderr=__import__("subprocess").DEVNULL)
except Exception:
    previous = ""
if previous and len(log.splitlines()) < len(previous.splitlines()):
    raise SystemExit("handoff log deletion detected")

agents = (root / "AGENTS.md").read_text(encoding="utf-8")
for marker in ("international/global", "Wise banking and Google Pay", "Do not introduce Vite", "Issue #1", "HEAD == origin/main"):
    if marker not in agents:
        raise SystemExit(f"AGENTS.md missing control: {marker}")

routes = ["index.html", "about.html", "services.html", "summer-launch-special.html", "blog.html", "contact.html", "quote-generator.html", "payment.html", "privacy-policy.html", "cookies.html"]
all_public = []
for name in routes:
    path = root / name
    if not path.is_file():
        raise SystemExit(f"missing active route: {name}")
    text = path.read_text(encoding="utf-8", errors="ignore")
    all_public.append(text)
    if text.count("<h1") != 1:
        raise SystemExit(f"route must contain exactly one H1: {name}")
    if not re.search(r"<title>.*?</title>", text, re.I | re.S):
        raise SystemExit(f"route missing title: {name}")
    if not re.search(r'<meta name="description"', text, re.I):
        raise SystemExit(f"route missing description: {name}")
    if '<link rel="canonical"' not in text:
        raise SystemExit(f"route missing canonical: {name}")
    if 'href="privacy-policy.html"' not in text or 'href="cookies.html"' not in text:
        raise SystemExit(f"route missing privacy/cookie links: {name}")

public = "\n".join(all_public)
for marker in ("Capitec", "PayFast", "Fish Hoek", "Cape Town", "South Africa", "en_ZA", "ZAR"):
    if marker.lower() in public.lower():
        raise SystemExit(f"V3 active source contains V5/local marker: {marker}")
for marker in ("Wise", "Google Pay"):
    if marker not in public:
        raise SystemExit(f"V3 active payment marker missing: {marker}")
if re.search(r"\bVite\b", public, re.I):
    raise SystemExit("Vite workflow marker found in active V3 public source")

try:
    ET.parse(root / "sitemap.xml")
except ET.ParseError as exc:
    raise SystemExit(f"invalid sitemap XML: {exc}")
sitemap = (root / "sitemap.xml").read_text(encoding="utf-8")
for name in routes:
    if name == "index.html":
        expected = "https://lilycaramel2.github.io/CDS-TEST-V3/"
    else:
        expected = f"https://lilycaramel2.github.io/CDS-TEST-V3/{name}"
    if expected not in sitemap:
        raise SystemExit(f"sitemap missing route: {name}")
robots = (root / "robots.txt").read_text(encoding="utf-8")
if "Sitemap:" not in robots or "sitemap.xml" not in robots:
    raise SystemExit("robots.txt missing sitemap declaration")

print(f"V3 governance passed: {len(routes)} routes, international identity/payment lock, compliance and sitemap parity")
