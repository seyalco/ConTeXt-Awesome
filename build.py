#!/usr/bin/env python3
"""Build, verify, and generate visual previews for ConTeXt-Awesome."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent
CATALOG_PATH = ROOT / "catalog.json"
OUTPUTS_DIR = ROOT / "outputs"
PREVIEWS_DIR = OUTPUTS_DIR / "previews"
BUILD_ROOT = ROOT / ".build"
DESIGN_LOG_DIR = ROOT / "design-log"

BINARY_ASSET_EXTS = {".ttf", ".otf", ".png", ".jpg", ".jpeg", ".webp", ".svg"}
MAX_IMAGE_BYTES = 2 * 1024 * 1024   # 2 MB cap per image/texture
MAX_FONT_BYTES = 10 * 1024 * 1024   # 10 MB cap per font file
SHA256_RE = re.compile(r"^[0-9a-f]{64}$")
VER_RE = re.compile(r"^\[VERSION:\s*(\d+)\]\s*$")
ERROR_LOG_RE = re.compile(
    r"fatal error|undefined control sequence|tex error on line|! LuaTeX error",
    re.IGNORECASE,
)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest().lower()


def load_catalog() -> dict[str, Any]:
    return json.loads(CATALOG_PATH.read_text(encoding="utf-8"))


def detect_context_version() -> str:
    try:
        res = subprocess.run(
            ["context", "--version"],
            capture_output=True,
            text=True,
            check=True,
        )
        m = re.search(r"current version:\s*([0-9.\s:]+)", res.stdout)
        return m.group(1).strip() if m else "unknown"
    except Exception:
        return "unavailable"


def pdf_page_count(pdf_path: Path) -> int | None:
    if not shutil.which("pdfinfo"):
        return None
    try:
        res = subprocess.run(
            ["pdfinfo", str(pdf_path)],
            capture_output=True,
            text=True,
            check=True,
        )
        for line in res.stdout.splitlines():
            if line.startswith("Pages:"):
                return int(line.split(":", 1)[1].strip())
    except Exception:
        return None
    return None


def render_thumbnail(pdf_path: Path, slug: str) -> Path | None:
    if not shutil.which("pdftoppm"):
        return None
    PREVIEWS_DIR.mkdir(parents=True, exist_ok=True)
    prefix = PREVIEWS_DIR / slug
    subprocess.run(
        [
            "pdftoppm",
            "-png",
            "-r",
            "140",
            "-f",
            "1",
            "-l",
            "1",
            "-singlefile",
            str(pdf_path),
            str(prefix),
        ],
        check=True,
        capture_output=True,
        text=True,
    )
    out = prefix.with_suffix(".png")
    return out if out.is_file() else None


def compile_entry(entry: dict[str, Any], thumbnails: bool = False) -> dict[str, Any]:
    slug = entry["id"]
    src_dir = ROOT / entry["path"]
    entrypoint = entry["entrypoint"]
    build_dir = BUILD_ROOT / slug
    if build_dir.exists():
        shutil.rmtree(build_dir)
    build_dir.mkdir(parents=True, exist_ok=True)

    # Compile inside source directory using --result pointing to isolated .build/<slug>/main
    # and clean any stray auxiliary files if created in build_dir.
    # Actually: copy sample directory into .build/<slug>/work while preserving relative depth
    # so ../../../shared/... resolves cleanly without dirtying the source tree!
    rel_depth = len(Path(entry["path"]).parts)
    # Create a mirrored path inside .build/<slug>/<entry['path']> with symlink to shared/
    mirror_root = build_dir / "repo"
    mirror_root.mkdir(parents=True, exist_ok=True)
    (mirror_root / "build.py").symlink_to(ROOT / "build.py")
    (mirror_root / "shared").symlink_to(ROOT / "shared")
    work_dir = mirror_root / entry["path"]
    shutil.copytree(src_dir, work_dir)

    cmd = ["context", "--nonstopmode", "--batchmode", entrypoint]
    res = subprocess.run(
        cmd,
        cwd=work_dir,
        capture_output=True,
        text=True,
    )
    log_path = work_dir / (Path(entrypoint).stem + ".log")
    compile_log = log_path.read_text(encoding="utf-8", errors="replace") if log_path.is_file() else res.stdout + "\n" + res.stderr
    (build_dir / "compile.log").write_text(compile_log, encoding="utf-8")

    pdf_src = work_dir / (Path(entrypoint).stem + ".pdf")
    if res.returncode != 0 or not pdf_src.is_file() or pdf_src.stat().st_size == 0:
        return {
            "id": slug,
            "ok": False,
            "error": f"ConTeXt exited with {res.returncode} (see .build/{slug}/compile.log)",
        }

    header = pdf_src.read_bytes()[:5]
    if header != b"%PDF-":
        return {"id": slug, "ok": False, "error": "Output file lacks %PDF- magic header"}

    if ERROR_LOG_RE.search(compile_log):
        m = ERROR_LOG_RE.search(compile_log)
        return {
            "id": slug,
            "ok": False,
            "error": f"TeX error detected in compile.log: {m.group(0)}",
        }

    OUTPUTS_DIR.mkdir(parents=True, exist_ok=True)
    out_pdf = OUTPUTS_DIR / f"{slug}.pdf"
    shutil.copy2(pdf_src, out_pdf)

    thumb_rel = None
    if thumbnails:
        thumb = render_thumbnail(out_pdf, slug)
        if thumb:
            thumb_rel = str(thumb.relative_to(ROOT))

    return {
        "id": slug,
        "title": entry["title"],
        "category": entry["category"],
        "ok": True,
        "pdf": str(out_pdf.relative_to(ROOT)),
        "size_bytes": out_pdf.stat().st_size,
        "pages": pdf_page_count(out_pdf),
        "thumbnail": thumb_rel,
    }


def verify_repo() -> list[str]:
    errors: list[str] = []
    catalog = load_catalog()
    entries = catalog.get("entries", [])
    if not entries:
        errors.append("catalog.json has no entries")
        return errors

    seen_ids: set[str] = set()
    catalog_paths: set[str] = set()
    for entry in entries:
        slug = entry.get("id", "")
        rel_path = entry.get("path", "")
        if not slug or not re.match(r"^[a-z0-9-]+$", slug):
            errors.append(f"Invalid entry id: {slug!r}")
        if slug in seen_ids:
            errors.append(f"Duplicate entry id: {slug}")
        seen_ids.add(slug)
        catalog_paths.add(rel_path)

        entry_dir = ROOT / rel_path
        if not entry_dir.is_dir():
            errors.append(f"{slug}: directory missing ({rel_path})")
            continue
        ep = entry_dir / entry.get("entrypoint", "main.ctx")
        if not ep.is_file():
            errors.append(f"{slug}: entrypoint missing ({ep.relative_to(ROOT)})")
        readme = entry_dir / "README.md"
        if not readme.is_file():
            errors.append(f"{slug}: missing README.md")
        else:
            rtext = readme.read_text(encoding="utf-8")
            for required in ("## Overview", "## Key ConTeXt Tricks", "## Build", "## AI Agent Reuse Hints"):
                if required not in rtext:
                    errors.append(f"{slug}: README.md missing section {required!r}")

    # Check filesystem samples/ and templates/ match catalog 1:1
    disk_dirs: set[str] = set()
    for grp in ("templates",):
        if (ROOT / grp).is_dir():
            for d in (ROOT / grp).iterdir():
                if d.is_dir():
                    disk_dirs.add(str(d.relative_to(ROOT)))
    if (ROOT / "samples").is_dir():
        for cat in (ROOT / "samples").iterdir():
            if cat.is_dir():
                for d in cat.iterdir():
                    if d.is_dir():
                        disk_dirs.add(str(d.relative_to(ROOT)))

    for extra in sorted(disk_dirs - catalog_paths):
        errors.append(f"Uncataloged directory on disk: {extra}")

    # Binary asset hygiene: dedup SHA-256 + size limits + forbidden artifacts in source tree
    seen_hashes: dict[str, str] = {}
    binary_files: dict[str, str] = {}
    for p in sorted(ROOT.rglob("*")):
        rel = str(p.relative_to(ROOT))
        top = p.relative_to(ROOT).parts[0]
        if top in {".git", ".build", "outputs", "__pycache__"}:
            continue
        if not p.is_file():
            continue
        ext = p.suffix.lower()
        if ext in {".pdf", ".tuc"} or p.name.endswith("~") or p.name.startswith("#"):
            errors.append(f"Forbidden generated/temp file in repository tree: {rel}")
        if ext == ".log" and top != "design-log":
            errors.append(f"TeX log file outside design-log/: {rel}")
        if ext in BINARY_ASSET_EXTS:
            size = p.stat().st_size
            limit = MAX_FONT_BYTES if ext in {".ttf", ".otf"} else MAX_IMAGE_BYTES
            if size > limit:
                errors.append(f"Binary asset exceeds size cap ({size} > {limit}): {rel}")
            digest = sha256_file(p)
            if digest in seen_hashes:
                errors.append(f"Duplicate binary asset (identical SHA-256): {rel} == {seen_hashes[digest]}")
            else:
                seen_hashes[digest] = rel
            binary_files[rel] = digest

    # ALP ledger verification
    ledger_targets: dict[str, str] = {}
    if not DESIGN_LOG_DIR.is_dir():
        errors.append("Missing design-log/ directory for ALP ledgers")
    else:
        for log_path in sorted(DESIGN_LOG_DIR.rglob("*.log")):
            header: dict[str, str] = {}
            blocks: list[tuple[int, dict[str, str]]] = []
            cur_ver: int | None = None
            cur_map: dict[str, str] | None = None
            for raw in log_path.read_text(encoding="utf-8").splitlines():
                s = raw.strip()
                if not s or s.startswith("#"):
                    continue
                m = VER_RE.match(s)
                if m:
                    if cur_ver is not None and cur_map is not None:
                        blocks.append((cur_ver, cur_map))
                    cur_ver, cur_map = int(m.group(1)), {}
                    continue
                if ":" in s:
                    k, v = s.split(":", 1)
                    (cur_map if cur_map is not None else header)[k.strip()] = v.strip()
            if cur_ver is not None and cur_map is not None:
                blocks.append((cur_ver, cur_map))
            if not blocks:
                errors.append(f"ALP ledger missing [VERSION: N]: {log_path.relative_to(ROOT)}")
                continue
            blocks.sort(key=lambda b: b[0], reverse=True)
            _, latest = blocks[0]
            exp_path = header.get("TARGET_EXPORT_PATH", "")
            exp_sha = latest.get("EXPORT_SHA256", "").lower()
            if not exp_path or ".." in exp_path.split("/") or exp_path.startswith("/"):
                errors.append(f"Unsafe TARGET_EXPORT_PATH in {log_path.relative_to(ROOT)}: {exp_path!r}")
                continue
            if not SHA256_RE.match(exp_sha):
                errors.append(f"Invalid EXPORT_SHA256 in {log_path.relative_to(ROOT)}: {exp_sha!r}")
                continue
            ledger_targets[exp_path] = exp_sha
            target_file = ROOT / exp_path
            if target_file.is_file():
                actual = sha256_file(target_file)
                if actual != exp_sha:
                    errors.append(f"ALP SHA-256 mismatch for {exp_path}: ledger={exp_sha}, disk={actual}")

        for rel in sorted(binary_files):
            if rel not in ledger_targets:
                errors.append(f"Binary asset missing ALP ledger in design-log/: {rel}")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Build and verify ConTeXt-Awesome samples & templates.")
    parser.add_argument("--all", action="store_true", help="Compile all cataloged samples and templates")
    parser.add_argument("--sample", help="Compile a single sample/template by id")
    parser.add_argument("--list", action="store_true", help="List all cataloged samples and templates")
    parser.add_argument("--verify", action="store_true", help="Verify catalog, READMEs, ALP ledgers, and dedup rules")
    parser.add_argument("--thumbnails", action="store_true", help="Render page-1 PNG preview thumbnails")
    parser.add_argument("--jobs", type=int, default=min(4, os.cpu_count() or 2), help="Parallel build workers")
    args = parser.parse_args()

    catalog = load_catalog()
    entries = catalog["entries"]

    if args.list:
        for e in entries:
            print(f"{e['id']:28s}  [{e['category']:21s}]  ({e['language']:9s})  {e['title']}")
        return 0

    if args.verify:
        errs = verify_repo()
        if errs:
            print(f"[FAIL] Verification found {len(errs)} issue(s):", file=sys.stderr)
            for err in errs:
                print(f"  - {err}", file=sys.stderr)
            return 1
        print(f"[PASS] Verified {len(entries)} catalog entries, READMEs, binary hygiene, and ALP ledgers.")
        return 0

    targets = entries
    if args.sample:
        targets = [e for e in entries if e["id"] == args.sample]
        if not targets:
            print(f"[ERROR] Unknown sample id: {args.sample}", file=sys.stderr)
            return 2
    elif not args.all:
        parser.print_help()
        return 0

    ctx_ver = detect_context_version()
    print(f"[BUILD] ConTeXt LMTX {ctx_ver} — compiling {len(targets)} target(s) with {args.jobs} worker(s)...")

    results: list[dict[str, Any]] = []
    # Warm ConTeXt's shared font cache sequentially on the first font-heavy entry
    # so parallel workers never race to write *.tma / *.tmd cache files on cold CI runners.
    remaining = list(targets)
    if len(remaining) > 1 and args.jobs > 1:
        warm_entry = next((e for e in remaining if e["id"] == "farnam-editorial"), remaining[0])
        remaining.remove(warm_entry)
        res = compile_entry(warm_entry, args.thumbnails)
        results.append(res)
        if res["ok"]:
            kb = res["size_bytes"] / 1024
            pages = res.get("pages") or "?"
            print(f"  [OK]   {res['id']:28s}  {pages:>3} p.  {kb:7.1f} KB  -> {res['pdf']}")
        else:
            print(f"  [FAIL] {res['id']:28s}  {res['error']}", file=sys.stderr)

    with ThreadPoolExecutor(max_workers=max(1, args.jobs)) as pool:
        futs = {pool.submit(compile_entry, e, args.thumbnails): e["id"] for e in remaining}
        for fut in as_completed(futs):
            res = fut.result()
            results.append(res)
            if res["ok"]:
                kb = res["size_bytes"] / 1024
                pages = res.get("pages") or "?"
                print(f"  [OK]   {res['id']:28s}  {pages:>3} p.  {kb:7.1f} KB  -> {res['pdf']}")
            else:
                print(f"  [FAIL] {res['id']:28s}  {res['error']}", file=sys.stderr)

    results.sort(key=lambda r: r["id"])
    OUTPUTS_DIR.mkdir(parents=True, exist_ok=True)
    report = {
        "context_version": ctx_ver,
        "total": len(results),
        "passed": sum(1 for r in results if r["ok"]),
        "failed": sum(1 for r in results if not r["ok"]),
        "results": results,
    }
    (OUTPUTS_DIR / "build-report.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(f"[SUMMARY] {report['passed']}/{report['total']} succeeded.")
    return 0 if report["failed"] == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
