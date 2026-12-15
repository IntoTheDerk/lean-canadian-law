#!/usr/bin/env python3
"""Canadian Law SourceProvider (consumer-side, Part II).

Reads the pinned Justice Canada laws-lois-xml snapshot that the
repo's own tools/fetch-source.sh produces. The snapshot revision is
pinned in semantica.toml; this provider refuses any other revision.
Spans are verbatim XML text (whitespace normalised, the repo's own
convention), never paraphrases. Original and normalised text are the
same string here because the XML text layer carries no markup inside
the spans we take; the sha256 is over the normalised span text.
"""
import hashlib, re, sys
from pathlib import Path
from lxml import etree

PINNED_REVISION = "855cdfc"

def _text(el):
    return re.sub(r"\s+", " ", "".join(el.itertext())).strip()

def snapshot_root(configured: str) -> Path:
    p = Path(configured).expanduser()
    if not (p / "eng").exists():
        raise SystemExit(f"source snapshot not found at {p}; run tools/fetch-source.sh")
    return p

def check_revision(root: Path) -> str:
    import subprocess
    out = subprocess.run(["git", "-C", str(root), "rev-parse", "--short=7", "HEAD"],
                         capture_output=True, text=True)
    rev = out.stdout.strip()
    if rev != PINNED_REVISION:
        raise SystemExit(f"snapshot revision {rev!r} != pinned {PINNED_REVISION!r}")
    return rev

def section_text(root: Path, lang: str, act: str, label: str) -> str:
    sub = "eng/acts" if lang == "en" else "fra/lois"
    tree = etree.parse(str(root / sub / f"{act}.xml"))
    for sec in tree.iter():
        if sec.tag.endswith("Section"):
            lab = sec.find(".//{*}Label")
            if lab is not None and _text(lab) == label:
                return _text(sec)
    raise SystemExit(f"section {label} not found in {act} ({lang})")

def subsection_text(root: Path, lang: str, act: str, section: str, sub_label: str) -> str:
    sub = "eng/acts" if lang == "en" else "fra/lois"
    tree = etree.parse(str(root / sub / f"{act}.xml"))
    for sec in tree.iter():
        if sec.tag.endswith("Section"):
            lab = sec.find(".//{*}Label")
            if lab is not None and _text(lab) == section:
                for s in sec.iter():
                    if s.tag.endswith("Subsection"):
                        l2 = s.find("./{*}Label")
                        if l2 is not None and _text(l2) == sub_label:
                            return _text(s)
    raise SystemExit(f"subsection {section}{sub_label} not found in {act} ({lang})")

def span(source_id: str, lang: str, text: str) -> dict:
    return {"source_id": source_id, "language": lang, "text": text,
            "sha256": hashlib.sha256(text.encode("utf-8")).hexdigest()}
