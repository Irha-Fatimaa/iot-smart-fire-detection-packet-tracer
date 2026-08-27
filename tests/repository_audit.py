"""Dependency-free integrity and documentation audit for the public repository."""

from __future__ import annotations

import hashlib
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]

EXPECTED_FILES = {
    ".github/workflows/tests.yml",
    ".gitattributes",
    ".gitignore",
    "README.md",
    "assets/part-01-domestic-topology.png",
    "assets/part-02-city-topology.jpg",
    "docs/addressing-plan.md",
    "docs/network-design.md",
    "docs/simulation-files.md",
    "docs/testing-guide.md",
    "reports/project_report_public.pdf",
    "simulations/part-01-domestic-iot-fire-detection.pkt",
    "simulations/part-02-smart-city-network.pkt",
    "tests/repository_audit.py",
}

PACKET_TRACER_FILES = {
    "simulations/part-01-domestic-iot-fire-detection.pkt": (
        102_586,
        "b44f6583a622df92605af68694bb54e14e105e7688cb56f856ef4d2850bcdf75",
    ),
    "simulations/part-02-smart-city-network.pkt": (
        151_915,
        "dcf9e9c0fca4283e388c465ab32ad2a3ecacb3c02893ae9f3c2b7c7f5ee329fe",
    ),
}

REQUIRED_README_SECTIONS = {
    "## Project objectives",
    "## Requirements",
    "## Run the project on Windows",
    "## Suggested verification commands",
    "## Addressing summary",
    "## Automated repository audit",
    "## Limitations",
    "## Contributor",
}


def digest(path: Path) -> str:
    hasher = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            hasher.update(block)
    return hasher.hexdigest()


def main() -> None:
    failures: list[str] = []

    for relative in sorted(EXPECTED_FILES):
        path = ROOT / relative
        if not path.is_file():
            failures.append(f"missing required file: {relative}")
        elif path.stat().st_size == 0:
            failures.append(f"empty required file: {relative}")

    for relative, (expected_size, expected_hash) in PACKET_TRACER_FILES.items():
        path = ROOT / relative
        if not path.exists():
            continue
        if path.stat().st_size != expected_size:
            failures.append(f"unexpected size for {relative}")
        if digest(path) != expected_hash:
            failures.append(f"checksum mismatch for {relative}")

    readme_path = ROOT / "README.md"
    if readme_path.exists():
        readme = readme_path.read_text(encoding="utf-8")
        for heading in sorted(REQUIRED_README_SECTIONS):
            if heading not in readme:
                failures.append(f"README section missing: {heading}")
        for link in (
            "assets/part-01-domestic-topology.png",
            "assets/part-02-city-topology.jpg",
            "docs/testing-guide.md",
            "reports/project_report_public.pdf",
        ):
            if link not in readme:
                failures.append(f"README link missing: {link}")

    public_text_paths = [
        *ROOT.rglob("*.md"),
        *ROOT.rglob("*.yml"),
        *ROOT.rglob("*.py"),
    ]
    corpus = "\n".join(
        path.read_text(encoding="utf-8", errors="ignore")
        for path in public_text_paths
    )
    enrollment_pattern = re.compile(r"\b\d{2}-\d{6}-\d{3}\b")
    at_sign = "\x40"
    email_pattern = re.compile(r"\b[^\s" + at_sign + r"]+" + at_sign + r"[^\s" + at_sign + r"]+\.[^\s" + at_sign + r"]+\b")
    if enrollment_pattern.search(corpus):
        failures.append("public text contains an enrollment-style identifier")
    if email_pattern.search(corpus):
        failures.append("public text contains an email address")

    pdf_path = ROOT / "reports/project_report_public.pdf"
    if pdf_path.exists() and pdf_path.read_bytes()[:5] != b"%PDF-":
        failures.append("public report is not a valid PDF file")

    png_path = ROOT / "assets/part-01-domestic-topology.png"
    if png_path.exists() and png_path.read_bytes()[:8] != b"\x89PNG\r\n\x1a\n":
        failures.append("Part 1 preview is not a valid PNG file")

    jpg_path = ROOT / "assets/part-02-city-topology.jpg"
    if jpg_path.exists() and jpg_path.read_bytes()[:2] != b"\xff\xd8":
        failures.append("Part 2 preview is not a valid JPEG file")

    if failures:
        print("Repository audit FAILED")
        for failure in failures:
            print(f"- {failure}")
        raise SystemExit(1)

    print("Repository audit PASSED")
    print(f"- {len(EXPECTED_FILES)} required files verified")
    print("- both Packet Tracer checksums verified")
    print("- README sections and links verified")
    print("- privacy patterns checked")
    print("- PDF and image signatures verified")


if __name__ == "__main__":
    main()
