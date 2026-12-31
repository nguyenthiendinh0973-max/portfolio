import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def read_text(rel_path):
    with open(os.path.join(ROOT, rel_path), encoding="utf-8") as f:
        return f.read()


def check_required_files():
    required = [
        "index.html",
        "styles.css",
        "avatar.jpg",
        "README.md",
        "robots.txt",
        "sitemap.xml",
        "manifest.webmanifest",
        "sw.js",
        "cv/CV_NguyenThienDinh_Software_Engineer.pdf",
        "cv/CV_NguyenThienDinh_Software_Engineer_VI.pdf",
        "docs/SAFEVAULT_ARCHITECTURE.md",
        "docs/PORTFOLIO_AND_DEMOS.md",
    ]
    missing = [p for p in required if not os.path.isfile(os.path.join(ROOT, p))]
    assert not missing, f"Missing required files: {missing}"


def check_no_hardcoded_secrets():
    files_to_scan = ["index.html", "Code.gs", "sw.js", "README.md", "knowledge_base.txt"]
    secret_patterns = [
        re.compile(r"AIza[0-9A-Za-z\-_]{20,}"),
        re.compile(r"AQ\.[0-9A-Za-z\-_]{20,}"),
        re.compile(r"whsec_live_[0-9A-Za-z]+"),
        re.compile(r"sk-[0-9A-Za-z]{20,}"),
        re.compile(r"ghp_[0-9A-Za-z]{20,}"),
        re.compile(r"BEGIN PRIVATE KEY"),
    ]
    hits = []
    for rel in files_to_scan:
        content = read_text(rel)
        for pat in secret_patterns:
            if pat.search(content):
                hits.append((rel, pat.pattern))
    assert not hits, f"Potential secrets found in source: {hits}"


def check_html_and_i18n():
    html = read_text("index.html")

    ld_match = re.search(
        r'<script type="application/ld\+json">([\s\S]*?)</script>', html
    )
    assert ld_match, "Missing JSON-LD structured data"
    json.loads(ld_match.group(1))

    keys = set(re.findall(r'data-i18n="([^"]+)"', html))
    vi_block = html.split("const I18N_DATA")[1].split("en: {")[0]
    en_block = html.split("const I18N_DATA")[1].split("en: {")[1]
    missing_vi = [k for k in sorted(keys) if f"{k}:" not in vi_block]
    missing_en = [k for k in sorted(keys) if f"{k}:" not in en_block]
    assert not missing_vi, f"Missing VI i18n keys: {missing_vi}"
    assert not missing_en, f"Missing EN i18n keys: {missing_en}"

    for fn in [
        "openRecruiterView",
        "closeRecruiterView",
        "runDataOptimize",
        "analyzeSqlQuery",
        "runBigOBenchmark",
        "inspectJwt",
        "computeHmac",
        "evaluateMqtt",
        "resetLab",
    ]:
        assert f"function {fn}" in html, f"Missing JS handler: {fn}"

    assert "LIVE EXECUTION" in html and "SIMULATION" in html, "Missing Lab execution badges"
    assert "recruiterViewModal" in html, "Missing Recruiter View modal"
    assert "API_KEY_ADMIN_HASH" not in html, "Client-side hardcoded password hash should not exist"

    gs = read_text("Code.gs")
    assert "checkRateLimit" in gs and "recordUniqueVisitor" in gs, "Missing Code.gs rate limit / visitor counter"


def check_manifest_and_sw():
    manifest = json.loads(read_text("manifest.webmanifest"))
    assert manifest.get("name") and manifest.get("start_url"), "Invalid manifest.webmanifest"
    sw = read_text("sw.js")
    assert "OFFLINE_ASSETS" in sw and "caches.open" in sw, "Invalid sw.js"


def main():
    check_required_files()
    check_no_hardcoded_secrets()
    check_html_and_i18n()
    check_manifest_and_sw()
    print("ALL PORTFOLIO QA CHECKS PASSED")


if __name__ == "__main__":
    main()
