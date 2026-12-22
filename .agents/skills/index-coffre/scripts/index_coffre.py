#!/usr/bin/env python3
"""Indice locale deterministico SQLite FTS5 + Grafo per mondi DMs_Companion.

Zero dipendenze esterne: solo libreria standard Python 3 + sqlite3 (FTS5).
Funziona sia con sia senza Obsidian / frontmatter YAML.
"""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict, deque
import json
import math
import os
from pathlib import Path
import posixpath
import re
import sqlite3
import sys
import time
import urllib.parse
from typing import Any


SCRIPT_DIR = Path(__file__).resolve().parent
VAULT_ROOT = SCRIPT_DIR.parent
DB_PATH = SCRIPT_DIR / "vault_index.db"
DB_TMP_PATH = SCRIPT_DIR / "vault_index.db.tmp"
CUSTOM_ISLANDS_PATH = SCRIPT_DIR / "iles_custom.json"

DEFAULT_EXCLUDE_DIRS = {
    ".git",
    ".obsidian",
    ".venv",
    "Excalidraw",
    "import",
    "strumenti_indice",
    "index_tools",
    "outils_index",
    "index_werkzeuge",
    "node_modules",
    ".agents",
    ".github",
    ".claude",
    ".codex",
    "graphify-out",
}

DEFAULT_AREA_KEYS = (
    "zone",
    "region",
    "province",
    "domaine",
    "continent",
    "plan",
    "area",
)

BIBLE_FILENAMES = {
    "BIBBIA DELL'AMBIENTAZIONE.md",
    "SETTING_BIBLE.md",
    "BIBLE_DE_L_UNIVERS.md",
    "WELTENBIBEL.md",
}

META_TYPES = {"index", "dashboard", "bible", "pj_original", "pj_module", "campagne"}

BADGE_RE = re.compile(
    r"Vérifié\s*:\s*([A-Za-z0-9_-]+)\s*\|\s*Modifié\s*:\s*([A-Za-z0-9_-]*)",
    re.IGNORECASE,
)
CONOSCENZA_RE = re.compile(
    r"^\s*>\s*\*\*Connaissance\s*:\*\*\s*(.+?)\s*$",
    re.IGNORECASE,
)
SEGRETO_CALLOUT_RE = re.compile(
    r"^\s*>\s*\[!warning\]-?\s*.*(?:Segreto\s+DM|Solo\s+Master|GM\s+Secret|DM\s+Secret)",
    re.IGNORECASE,
)
SOLO_MASTER_TEXT_RE = re.compile(r"\b(?:MJ\s+seul|MJ\s+uniquement|Secret\s+MJ)\b", re.IGNORECASE)
LACUNA_RE = re.compile(r"\[A_DEFINIR_MJ(?:\s*:[^\]]*)?\]", re.IGNORECASE)
HEADING_RE = re.compile(r"^(#{1,3})\s+(.+?)\s*$")
FENCE_RE = re.compile(r"^\s*(```|~~~)")
MD_LINK_RE = re.compile(r"(?<!!)\[[^\]]+\]\(([^)#\s]+\.md)(?:#[^)]*)?\)")
TOMO_RE = re.compile(r"^(\d{2}_[^/]+)$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")

COLOR_PALETTE = [
    "#E74C3C",
    "#3498DB",
    "#2ECC71",
    "#E67E22",
    "#9B59B6",
    "#1ABC9C",
    "#F1C40F",
    "#E84393",
    "#00CEC9",
    "#D35400",
    "#6C5CE7",
    "#95A5A6",
]

COMPACT_QUERY = (
    "-tag:#type/index -tag:#type/dashboard -tag:#type/bible "
    "-tag:#type/pj-original -tag:#type/pj-module -tag:#type/campagne"
)


VALID_ENGINE_OPTION_KEYS = (
    "colorGroups",
    "search",
    "hideUnresolved",
    "showAttachments",
    "showOrphans",
    "showTags",
    "localBacklinks",
    "localForelinks",
    "localInterlinks",
    "localJumps",
    "lineSizeMultiplier",
    "nodeSizeMultiplier",
    "showArrow",
    "textFadeMultiplier",
    "centerStrength",
    "linkDistance",
    "linkStrength",
    "repelStrength",
)


def slugify_simple(value: str) -> str:
    s = re.sub(r"[^a-z0-9]+", "-", value.strip().lower()).strip("-")
    return s or "default"


def detect_default_collapsed_legend_rows(
    config: dict[str, Any], eg_data: dict[str, Any]
) -> list[str]:
    cfg_rows = config.get("collapsedLegendRows")
    if isinstance(cfg_rows, list):
        return [str(x) for x in cfg_rows]
    states = eg_data.get("states", [])
    if isinstance(states, list):
        for st in states:
            if isinstance(st, dict) and isinstance(st.get("collapsedLegendRows"), list):
                return [str(x) for x in st["collapsedLegendRows"]]
    add_props = eg_data.get("additionalProperties", {})
    if isinstance(add_props, dict) and add_props:
        active = [
            str(k)
            for k, v in add_props.items()
            if isinstance(v, dict) and v.get("graph")
        ]
        if active:
            return active
        return [str(k) for k in add_props.keys()]
    return []


def hex_to_rgb(hex_color: str) -> int:
    s = hex_color.strip().lstrip("#")
    if len(s) != 6:
        return 9807270
    try:
        return (int(s[0:2], 16) * 65536) + (int(s[2:4], 16) * 256) + int(s[4:6], 16)
    except ValueError:
        return 9807270


def load_optional_config(config_path: Path | None = None) -> dict[str, Any]:
    path = config_path or CUSTOM_ISLANDS_PATH
    if not path.is_file():
        return {}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else {}
    except (OSError, json.JSONDecodeError) as exc:
        print(f"[AVVISO] Config custom non valida ({path}): {exc}", file=sys.stderr)
        return {}


def get_exclude_dirs(config: dict[str, Any]) -> set[str]:
    extra = config.get("exclude_dirs", [])
    excludes = set(DEFAULT_EXCLUDE_DIRS)
    if isinstance(extra, list):
        excludes.update(str(item).strip("/\\") for item in extra if item)
    return excludes


def get_area_keys(config: dict[str, Any]) -> tuple[str, ...]:
    custom = config.get("area_keys")
    if isinstance(custom, list) and custom:
        return tuple(str(k).strip().lower() for k in custom if str(k).strip())
    return DEFAULT_AREA_KEYS


def iter_markdown_files(vault_root: Path, exclude_dirs: set[str]) -> list[Path]:
    result: list[Path] = []
    for dirpath, dirnames, filenames in os.walk(vault_root):
        dirnames[:] = sorted(
            d for d in dirnames if d not in exclude_dirs and not d.startswith(".git")
        )
        for name in sorted(filenames):
            if name.lower().endswith(".md"):
                result.append(Path(dirpath) / name)
    return result


def parse_scalar(value: str) -> Any:
    raw = value.strip()
    if raw == "" or raw.lower() in {"null", "~"}:
        return ""
    if (raw.startswith('"') and raw.endswith('"')) or (
        raw.startswith("'") and raw.endswith("'")
    ):
        return raw[1:-1]
    if raw.lower() == "true":
        return True
    if raw.lower() == "false":
        return False
    if raw.startswith("[") and raw.endswith("]"):
        inner = raw[1:-1].strip()
        if not inner:
            return []
        return [parse_scalar(part) for part in inner.split(",") if part.strip()]
    if re.fullmatch(r"-?\d+", raw):
        try:
            return int(raw)
        except ValueError:
            return raw
    return raw


def parse_yaml_frontmatter(text: str) -> tuple[dict[str, Any], str, int]:
    """Restituisce (frontmatter_dict, body_senza_fm, offset_riga_1based)."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}, text, 0
    end_idx = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            end_idx = idx
            break
    if end_idx is None:
        return {}, text, 0

    data: dict[str, Any] = {}
    current_list_key: str | None = None
    for line in lines[1:end_idx]:
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        if stripped.startswith("- ") and current_list_key:
            item = parse_scalar(stripped[2:])
            if not isinstance(data.get(current_list_key), list):
                data[current_list_key] = []
            data[current_list_key].append(item)
            continue
        if ":" in line:
            key, val = line.split(":", 1)
            k = key.strip().lower()
            v = val.strip()
            if v == "":
                data[k] = ""
                current_list_key = k
            else:
                parsed = parse_scalar(v)
                data[k] = parsed
                current_list_key = None if not isinstance(parsed, list) else k
        else:
            current_list_key = None

    body = "\n".join(lines[end_idx + 1 :])
    return data, body, end_idx + 1


def infer_tomo(rel_path: str) -> str:
    parts = rel_path.split("/")
    if len(parts) > 1 and TOMO_RE.match(parts[0]):
        return parts[0]
    return "racine"


def infer_tipo(rel_path: str, name: str) -> str:
    low = rel_path.lower()
    if name in BIBLE_FILENAMES:
        return "bible"
    if name.upper() == "DASHBOARD_OBSIDIAN.MD":
        return "dashboard"
    if name.upper() == "README.MD":
        return "index"
    if low.startswith("01_"):
        return "cosmologia"
    if low.startswith("02_"):
        return "regione" if "/regioni/" in low or "/cornici/" in low else "geografia"
    if low.startswith("03_"):
        if "pettegolezzi" in low or "dicerie" in low:
            return "diceria"
        if "/usanze/" in low:
            return "usanza"
        if "/festival" in low or "/occorrenze" in low:
            return "festival"
        if "/eventi/" in low:
            return "evento"
        return "societa"
    if low.startswith("04_"):
        return "legge"
    if low.startswith("05_"):
        if "/giocanti/" in low or "/pg/" in low:
            return "pg"
        return "png"
    if low.startswith("06_"):
        return "luogo"
    if low.startswith("07_"):
        return "fazione"
    if low.startswith("08_"):
        return "oggetto"
    if low.startswith("09_"):
        if "/sessioni/" in low:
            return "sessione"
        return "campagna"
    if low.startswith("10_"):
        if "calendario" in low:
            return "calendario"
        return "cronologia"
    return "documento"


def normalize_tag(tag: Any) -> str:
    t = str(tag).strip().lstrip("#").lower()
    return t


def extract_first_badge(text: str) -> tuple[str, str]:
    m = BADGE_RE.search(text)
    if not m:
        return "NON_VALIDE", ""
    ver = m.group(1).strip()
    mod = m.group(2).strip()
    return ver or "NON_VALIDE", mod


def extract_title(fm: dict[str, Any], body: str, rel_path: str) -> str:
    for key in ("titre", "pj"):
        val = fm.get(key)
        if isinstance(val, str) and val.strip():
            return val.strip()
    in_fence = False
    for line in body.splitlines():
        if FENCE_RE.match(line):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        if line.startswith("# "):
            return line[2:].strip()
    stem = Path(rel_path).stem
    if stem.upper() == "README":
        parent = Path(rel_path).parent.name
        return parent or "Indice"
    return stem.replace("_", " ")


def parse_sections(
    body: str, line_offset: int, file_has_secret_tag: bool
) -> list[dict[str, Any]]:
    lines = body.splitlines()
    if not lines:
        return []
    headings: list[tuple[int, int, str]] = []
    in_fence = False
    for idx, line in enumerate(lines):
        if FENCE_RE.match(line):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        m = HEADING_RE.match(line)
        if m:
            headings.append((idx, len(m.group(1)), m.group(2).strip()))

    sections: list[dict[str, Any]] = []
    if not headings:
        raw = "\n".join(lines)
        conoscenza = extract_conoscenza(lines)
        is_secret = file_has_secret_tag or detect_secret(lines, conoscenza)
        sections.append(
            {
                "heading": "(Corpo)",
                "level": 1,
                "start_line": line_offset + 1,
                "end_line": line_offset + len(lines),
                "conoscenza": conoscenza,
                "is_segreto_dm": 1 if is_secret else 0,
                "body": raw,
            }
        )
        return sections

    for i, (start_idx, level, heading) in enumerate(headings):
        end_idx = headings[i + 1][0] - 1 if i + 1 < len(headings) else len(lines) - 1
        sec_lines = lines[start_idx : end_idx + 1]
        conoscenza = extract_conoscenza(sec_lines)
        is_secret = file_has_secret_tag or detect_secret(sec_lines, conoscenza)
        sections.append(
            {
                "heading": heading,
                "level": level,
                "start_line": line_offset + start_idx + 1,
                "end_line": line_offset + end_idx + 1,
                "conoscenza": conoscenza,
                "is_segreto_dm": 1 if is_secret else 0,
                "body": "\n".join(sec_lines),
            }
        )
    return sections


def extract_conoscenza(lines: list[str]) -> str:
    found: list[str] = []
    for line in lines:
        m = CONOSCENZA_RE.match(line)
        if m:
            found.append(m.group(1).strip())
    return " | ".join(found)


def detect_secret(lines: list[str], conoscenza: str) -> bool:
    if conoscenza and SOLO_MASTER_TEXT_RE.search(conoscenza):
        return True
    for line in lines:
        if SEGRETO_CALLOUT_RE.search(line):
            return True
    return False


def extract_links(body: str, src_rel: str, valid_paths: set[str]) -> Counter[str]:
    counts: Counter[str] = Counter()
    src_dir = posixpath.dirname(src_rel)
    in_fence = False
    for line in body.splitlines():
        if FENCE_RE.match(line):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        for match in MD_LINK_RE.finditer(line):
            target = match.group(1).strip()
            if not target or target.startswith(("http://", "https://", "mailto:")):
                continue
            target = urllib.parse.unquote(target)
            joined = posixpath.normpath(
                posixpath.join(src_dir, target) if not target.startswith("/") else target.lstrip("/")
            )
            if joined in valid_paths and joined != src_rel:
                counts[joined] += 1
    return counts


def create_schema(conn: sqlite3.Connection) -> str:
    conn.executescript(
        """
        CREATE TABLE meta (
            key TEXT PRIMARY KEY,
            value TEXT NOT NULL
        );

        CREATE TABLE files (
            path TEXT PRIMARY KEY,
            title TEXT NOT NULL,
            tipo TEXT NOT NULL,
            tomo TEXT NOT NULL,
            area TEXT NOT NULL,
            stato TEXT NOT NULL,
            verificato TEXT NOT NULL,
            modificato TEXT NOT NULL,
            pg TEXT NOT NULL,
            luogo TEXT NOT NULL,
            luogo_padre TEXT NOT NULL,
            fazione TEXT NOT NULL,
            campagna TEXT NOT NULL,
            categoria TEXT NOT NULL,
            custode TEXT NOT NULL,
            sessione TEXT NOT NULL,
            lacune_count INTEGER NOT NULL DEFAULT 0,
            is_segreto_dm INTEGER NOT NULL DEFAULT 0,
            has_yaml INTEGER NOT NULL DEFAULT 0,
            mtime REAL NOT NULL DEFAULT 0
        );

        CREATE TABLE file_tags (
            path TEXT NOT NULL,
            tag TEXT NOT NULL,
            PRIMARY KEY (path, tag)
        );
        CREATE INDEX idx_file_tags_tag ON file_tags(tag);

        CREATE TABLE edges (
            src TEXT NOT NULL,
            dst TEXT NOT NULL,
            weight INTEGER NOT NULL DEFAULT 1,
            PRIMARY KEY (src, dst)
        );
        CREATE INDEX idx_edges_dst ON edges(dst);

        CREATE TABLE sections (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            path TEXT NOT NULL,
            heading TEXT NOT NULL,
            level INTEGER NOT NULL,
            start_line INTEGER NOT NULL,
            end_line INTEGER NOT NULL,
            conoscenza TEXT NOT NULL,
            is_segreto_dm INTEGER NOT NULL DEFAULT 0
        );
        CREATE INDEX idx_sections_path ON sections(path);
        """
    )

    tokenizer = "unicode61 remove_diacritics 2"
    try:
        conn.execute(
            f"""
            CREATE VIRTUAL TABLE sections_fts USING fts5(
                section_id UNINDEXED,
                path,
                title,
                heading,
                tags_str,
                conoscenza,
                body,
                tokenize='{tokenizer}'
            )
            """
        )
    except sqlite3.OperationalError:
        tokenizer = "unicode61"
        conn.execute(
            f"""
            CREATE VIRTUAL TABLE sections_fts USING fts5(
                section_id UNINDEXED,
                path,
                title,
                heading,
                tags_str,
                conoscenza,
                body,
                tokenize='{tokenizer}'
            )
            """
        )
    return tokenizer


def scan_vault_freshness(
    vault_root: Path, exclude_dirs: set[str]
) -> tuple[int, float]:
    files = iter_markdown_files(vault_root, exclude_dirs)
    max_mtime = 0.0
    for f in files:
        try:
            mt = f.stat().st_mtime
            if mt > max_mtime:
                max_mtime = mt
        except OSError:
            continue
    return len(files), max_mtime


def build_index(
    vault_root: Path = VAULT_ROOT,
    db_path: Path = DB_PATH,
    config_path: Path | None = None,
    sync_islands_after: bool = False,
) -> dict[str, Any]:
    t0 = time.perf_counter()
    config = load_optional_config(config_path)
    exclude_dirs = get_exclude_dirs(config)
    area_keys = get_area_keys(config)

    md_files = iter_markdown_files(vault_root, exclude_dirs)
    rel_map: dict[str, Path] = {}
    for fp in md_files:
        rel = fp.relative_to(vault_root).as_posix()
        rel_map[rel] = fp
    valid_paths = set(rel_map.keys())

    tmp_path = db_path.with_suffix(".db.tmp")
    tmp_path.parent.mkdir(parents=True, exist_ok=True)
    if tmp_path.exists():
        tmp_path.unlink()

    conn = sqlite3.connect(str(tmp_path))
    try:
        tokenizer = create_schema(conn)
        max_mtime = 0.0
        total_sections = 0
        total_edges = 0
        total_tags = 0
        total_lacune = 0

        for rel_path, fp in rel_map.items():
            try:
                raw_text = fp.read_text(encoding="utf-8", errors="replace")
                mtime = fp.stat().st_mtime
            except OSError:
                continue
            if mtime > max_mtime:
                max_mtime = mtime

            fm, body, line_offset = parse_yaml_frontmatter(raw_text)
            has_yaml = 1 if fm else 0
            badge_ver, badge_mod = extract_first_badge(body)

            tipo = str(fm.get("type", "")).strip().lower() or infer_tipo(rel_path, fp.name)
            tomo = str(fm.get("tome", "")).strip() or infer_tomo(rel_path)
            verificato = str(fm.get("verifie", "")).strip() or badge_ver
            modificato = str(fm.get("modifie", "")).strip() or badge_mod

            area = ""
            for key in area_keys:
                val = fm.get(key)
                if isinstance(val, str) and val.strip():
                    area = val.strip()
                    break

            raw_tags = fm.get("tags", [])
            tags: list[str] = []
            if isinstance(raw_tags, list):
                tags = [normalize_tag(t) for t in raw_tags if normalize_tag(t)]
            elif isinstance(raw_tags, str) and raw_tags.strip():
                tags = [normalize_tag(t) for t in raw_tags.split(",") if normalize_tag(t)]
            tags = sorted(set(tags))

            file_has_secret_tag = ("connaissance/mj-seul" in tags or "connaissance/mj-uniquement" in tags)
            title = extract_title(fm, body, rel_path)
            lacune_count = len(LACUNA_RE.findall(body))
            sections = parse_sections(body, line_offset, file_has_secret_tag)
            is_file_secret = 1 if (
                file_has_secret_tag or any(s["is_segreto_dm"] for s in sections)
            ) else 0

            conn.execute(
                """
                INSERT INTO files (
                    path, title, tipo, tomo, area, stato, verificato, modificato,
                    pg, luogo, luogo_padre, fazione, campagna, categoria, custode,
                    sessione, lacune_count, is_segreto_dm, has_yaml, mtime
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    rel_path,
                    title,
                    tipo,
                    tomo,
                    area,
                    str(fm.get("statut", "")).strip(),
                    verificato,
                    modificato,
                    str(fm.get("pj", "")).strip(),
                    str(fm.get("lieu", "")).strip(),
                    str(fm.get("lieu_parent", "")).strip(),
                    str(fm.get("faction", "")).strip(),
                    str(fm.get("campagne", "")).strip(),
                    str(fm.get("categorie", "")).strip(),
                    str(fm.get("gardien", "")).strip(),
                    str(fm.get("session", "")).strip(),
                    lacune_count,
                    is_file_secret,
                    has_yaml,
                    mtime,
                ),
            )
            total_lacune += lacune_count

            for tag in tags:
                conn.execute(
                    "INSERT OR IGNORE INTO file_tags (path, tag) VALUES (?, ?)",
                    (rel_path, tag),
                )
            total_tags += len(tags)

            edges = extract_links(body, rel_path, valid_paths)
            for dst, weight in edges.items():
                conn.execute(
                    "INSERT INTO edges (src, dst, weight) VALUES (?, ?, ?)",
                    (rel_path, dst, weight),
                )
            total_edges += len(edges)

            is_bible = tipo == "bible" or fp.name in BIBLE_FILENAMES
            tags_str = " ".join(tags)
            for sec in sections:
                cur = conn.execute(
                    """
                    INSERT INTO sections (
                        path, heading, level, start_line, end_line, conoscenza, is_segreto_dm
                    ) VALUES (?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        rel_path,
                        sec["heading"],
                        sec["level"],
                        sec["start_line"],
                        sec["end_line"],
                        sec["conoscenza"],
                        sec["is_segreto_dm"],
                    ),
                )
                sec_id = cur.lastrowid
                total_sections += 1
                if not is_bible:
                    conn.execute(
                        """
                        INSERT INTO sections_fts (
                            section_id, path, title, heading, tags_str, conoscenza, body
                        ) VALUES (?, ?, ?, ?, ?, ?, ?)
                        """,
                        (
                            sec_id,
                            rel_path,
                            title,
                            sec["heading"],
                            tags_str,
                            sec["conoscenza"],
                            sec["body"],
                        ),
                    )

        elapsed_ms = (time.perf_counter() - t0) * 1000.0
        meta_rows = {
            "built_at": time.strftime("%Y-%m-%d %H:%M:%S"),
            "file_count": str(len(rel_map)),
            "max_mtime": f"{max_mtime:.6f}",
            "tokenizer": tokenizer,
            "section_count": str(total_sections),
            "edge_count": str(total_edges),
            "tag_count": str(total_tags),
            "lacune_count": str(total_lacune),
            "build_ms": f"{elapsed_ms:.1f}",
        }
        conn.executemany(
            "INSERT INTO meta (key, value) VALUES (?, ?)", list(meta_rows.items())
        )
        conn.commit()
    finally:
        conn.close()

    os.replace(str(tmp_path), str(db_path))

    result = {
        "files": len(rel_map),
        "sections": total_sections,
        "edges": total_edges,
        "tags": total_tags,
        "lacune": total_lacune,
        "tokenizer": tokenizer,
        "elapsed_ms": elapsed_ms,
    }
    if sync_islands_after:
        sync_islands(vault_root=vault_root, db_path=db_path, config_path=config_path)
    return result


def is_db_stale(
    vault_root: Path = VAULT_ROOT,
    db_path: Path = DB_PATH,
    config_path: Path | None = None,
) -> tuple[bool, str]:
    if not db_path.is_file():
        return True, "database assente"
    config = load_optional_config(config_path)
    exclude_dirs = get_exclude_dirs(config)
    cur_count, cur_mtime = scan_vault_freshness(vault_root, exclude_dirs)
    try:
        conn = sqlite3.connect(str(db_path))
        meta = dict(conn.execute("SELECT key, value FROM meta").fetchall())
        conn.close()
    except sqlite3.Error:
        return True, "database illeggibile"
    old_count = int(meta.get("file_count", "-1"))
    old_mtime = float(meta.get("max_mtime", "-1"))
    if cur_count != old_count:
        return True, f"numero file cambiato ({old_count} -> {cur_count})"
    if cur_mtime > old_mtime + 1e-6:
        return True, "file .md modificato dopo l'ultima build"
    return False, "aggiornato"


def open_db(
    auto_rebuild: bool = True,
    vault_root: Path = VAULT_ROOT,
    db_path: Path = DB_PATH,
    config_path: Path | None = None,
) -> sqlite3.Connection:
    stale, reason = is_db_stale(vault_root, db_path, config_path)
    if stale:
        if auto_rebuild:
            build_index(vault_root=vault_root, db_path=db_path, config_path=config_path)
        elif not db_path.is_file():
            raise SystemExit(
                f"Indice non trovato ({reason}). Esegui prima: python outils_index/index_coffre.py build"
            )
        else:
            print(f"[AVVISO] Indice non aggiornato: {reason}", file=sys.stderr)
    conn = sqlite3.connect(str(db_path))
    conn.row_factory = sqlite3.Row
    return conn


def quote_fts_query(query: str) -> str:
    tokens = re.findall(r"\w+", query, flags=re.UNICODE)
    if not tokens:
        return f'"{query.replace(chr(34), chr(34) * 2)}"'
    return " ".join(f'"{tok}"' for tok in tokens)


def resolve_node(conn: sqlite3.Connection, query: str) -> str | None:
    q = query.strip()
    if not q:
        return None
    row = conn.execute("SELECT path FROM files WHERE path = ?", (q,)).fetchone()
    if row:
        return row["path"]
    q_low = q.lower()
    rows = conn.execute("SELECT path, title, tipo FROM files").fetchall()
    non_meta_rows = [r for r in rows if r["tipo"] not in META_TYPES]
    meta_rows = [r for r in rows if r["tipo"] in META_TYPES]
    for group in (non_meta_rows, meta_rows):
        for r in group:
            if Path(r["path"]).stem.lower() == q_low:
                return r["path"]
        for r in group:
            if r["title"].lower() == q_low:
                return r["path"]
        for r in group:
            if q_low in r["title"].lower() or q_low in r["path"].lower():
                return r["path"]
    return None


def cmd_build(args: argparse.Namespace) -> int:
    cfg = Path(args.config) if args.config else None
    res = build_index(config_path=cfg, sync_islands_after=args.sync_islands)
    print(
        f"Indice costruito in {res['elapsed_ms']:.1f} ms | "
        f"File: {res['files']} | Sezioni: {res['sections']} | "
        f"Archi: {res['edges']} | Tag: {res['tags']} | "
        f"Lacune: {res['lacune']} | Tokenizer: {res['tokenizer']}"
    )
    return 0


def cmd_status(args: argparse.Namespace) -> int:
    stale, reason = is_db_stale()
    eg_data = VAULT_ROOT / ".obsidian" / "plugins" / "extended-graph" / "data.json"
    eg_graph = VAULT_ROOT / ".obsidian" / "graph.json"
    print(f"Vault root: {VAULT_ROOT}")
    print(f"Database: {DB_PATH} ({'presente' if DB_PATH.is_file() else 'assente'})")
    print(f"Freschezza: {'OBSOLETO (' + reason + ')' if stale else 'AGGIORNATO'}")
    print(f"Extended Graph: {'rilevato' if eg_data.is_file() and eg_graph.is_file() else 'non rilevato'}")
    print(f"Config custom: {CUSTOM_ISLANDS_PATH.name} ({'presente' if CUSTOM_ISLANDS_PATH.is_file() else 'assente'})")
    if DB_PATH.is_file():
        conn = sqlite3.connect(str(DB_PATH))
        meta = dict(conn.execute("SELECT key, value FROM meta").fetchall())
        conn.close()
        print(
            f"Ultima build: {meta.get('built_at', '?')} ({meta.get('build_ms', '?')} ms) | "
            f"Tokenizer: {meta.get('tokenizer', '?')}"
        )
        print(
            f"File: {meta.get('file_count', '0')} | Sezioni: {meta.get('section_count', '0')} | "
            f"Archi: {meta.get('edge_count', '0')} | Tag: {meta.get('tag_count', '0')} | "
            f"Lacune: {meta.get('lacune_count', '0')}"
        )
    return 0


def cmd_search(args: argparse.Namespace) -> int:
    conn = open_db(auto_rebuild=not args.no_auto_rebuild)
    try:
        where_clauses: list[str] = []
        params: list[Any] = []
        if args.tipo:
            where_clauses.append("f.tipo = ?")
            params.append(args.tipo.lower())
        if args.tomo:
            where_clauses.append("f.tomo = ?")
            params.append(args.tomo)
        if args.area:
            where_clauses.append("LOWER(f.area) = LOWER(?)")
            params.append(args.area)
        if args.stato:
            where_clauses.append("LOWER(f.stato) = LOWER(?)")
            params.append(args.stato)
        if args.tag:
            t_norm = normalize_tag(args.tag)
            where_clauses.append(
                "EXISTS (SELECT 1 FROM file_tags ft WHERE ft.path = f.path AND (ft.tag = ? OR ft.tag LIKE ?))"
            )
            params.extend([t_norm, f"{t_norm}/%"])
        if args.solo_master:
            where_clauses.append("s.is_segreto_dm = 1")
        if args.no_segreti:
            where_clauses.append("s.is_segreto_dm = 0")

        where_sql = (" AND " + " AND ".join(where_clauses)) if where_clauses else ""
        sql = f"""
            SELECT
                f.path, f.title, f.tipo, s.heading, s.start_line, s.end_line,
                s.conoscenza, s.is_segreto_dm,
                snippet(sections_fts, 6, '[', ']', '...', 18) AS snip,
                bm25(sections_fts, 0.0, 2.0, 3.0, 2.5, 1.5, 1.0, 1.0) AS score
            FROM sections_fts
            JOIN sections s ON s.id = sections_fts.section_id
            JOIN files f ON f.path = s.path
            WHERE sections_fts MATCH ? {where_sql}
            ORDER BY score ASC
            LIMIT ?
        """
        rows = None
        try:
            rows = conn.execute(sql, [args.query, *params, args.limit]).fetchall()
        except sqlite3.OperationalError:
            safe_q = quote_fts_query(args.query)
            rows = conn.execute(sql, [safe_q, *params, args.limit]).fetchall()

        if args.include_bibbia:
            bible_rows = conn.execute(
                "SELECT path, title FROM files WHERE tipo = 'bible'"
            ).fetchall()
            if bible_rows:
                print(
                    f"[INFO] Bibbia presente ({', '.join(r['path'] for r in bible_rows)}); "
                    "esclusa di default da FTS per evitare duplicati."
                )

        if not rows:
            print("Nessun risultato trovato.")
            return 0
        for r in rows:
            flag = " [SECRET MJ]" if r["is_segreto_dm"] else ""
            print(
                f"- {r['path']}#L{r['start_line']}-L{r['end_line']} | "
                f"{r['title']} — {r['heading']} ({r['tipo']}){flag}"
            )
            if r["conoscenza"]:
                print(f"  Connaissance : {r['conoscenza']}")
            if r["snip"]:
                clean_snip = " ".join(r["snip"].splitlines())
                print(f"  {clean_snip}")
        return 0
    finally:
        conn.close()


def cmd_filter(args: argparse.Namespace) -> int:
    conn = open_db(auto_rebuild=not args.no_auto_rebuild)
    try:
        clauses: list[str] = []
        params: list[Any] = []
        if args.tipo:
            clauses.append("f.tipo = ?")
            params.append(args.tipo.lower())
        if args.tomo:
            clauses.append("f.tomo = ?")
            params.append(args.tomo)
        if args.area:
            clauses.append("LOWER(f.area) = LOWER(?)")
            params.append(args.area)
        if args.stato:
            clauses.append("LOWER(f.stato) = LOWER(?)")
            params.append(args.stato)
        if args.tag:
            for tag in args.tag:
                t_norm = normalize_tag(tag)
                clauses.append(
                    "EXISTS (SELECT 1 FROM file_tags ft WHERE ft.path = f.path AND (ft.tag = ? OR ft.tag LIKE ?))"
                )
                params.extend([t_norm, f"{t_norm}/%"])
        if args.lacune:
            clauses.append("f.lacune_count > 0")
        if args.non_convalidati:
            clauses.append("UPPER(f.verificato) = 'NON_VALIDE'")
        if args.modificati_post_audit:
            clauses.append(
                "UPPER(f.verificato) != 'NON_VALIDE' AND f.modificato != '' AND f.modificato > f.verificato"
            )
        if args.solo_master:
            clauses.append("f.is_segreto_dm = 1")

        where_sql = ("WHERE " + " AND ".join(clauses)) if clauses else ""
        sql = f"""
            SELECT f.* FROM files f
            {where_sql}
            ORDER BY f.path ASC
            LIMIT ?
        """
        rows = conn.execute(sql, [*params, args.limit]).fetchall()
        if not rows:
            print("Nessun file corrisponde ai filtri.")
            return 0
        for r in rows:
            extra = []
            if r["area"]:
                extra.append(f"area={r['area']}")
            if r["stato"]:
                extra.append(f"stato={r['stato']}")
            if r["lacune_count"]:
                extra.append(f"lacune={r['lacune_count']}")
            if r["is_segreto_dm"]:
                extra.append("SEGRETO DM")
            extra_str = (" | " + ", ".join(extra)) if extra else ""
            print(
                f"- {r['path']} ({r['tipo']}, {r['tomo']}) | "
                f"Verificato: {r['verificato']} | Modificato: {r['modificato'] or '-'}{extra_str}"
            )
        return 0
    finally:
        conn.close()


def cmd_neighbors(args: argparse.Namespace) -> int:
    conn = open_db(auto_rebuild=not args.no_auto_rebuild)
    try:
        node = resolve_node(conn, args.node)
        if not node:
            print(f"Nodo non trovato: {args.node}", file=sys.stderr)
            return 1
        meta_filter = ""
        if not args.include_meta:
            placeholders = ",".join("?" for _ in META_TYPES)
            meta_filter = f" AND f.tipo NOT IN ({placeholders})"
        meta_params = [] if args.include_meta else sorted(META_TYPES)

        out_rows = conn.execute(
            f"""
            SELECT e.dst AS path, e.weight, f.title, f.tipo
            FROM edges e JOIN files f ON f.path = e.dst
            WHERE e.src = ? {meta_filter}
            ORDER BY e.weight DESC, e.dst ASC
            LIMIT ?
            """,
            [node, *meta_params, args.limit],
        ).fetchall()
        in_rows = conn.execute(
            f"""
            SELECT e.src AS path, e.weight, f.title, f.tipo
            FROM edges e JOIN files f ON f.path = e.src
            WHERE e.dst = ? {meta_filter}
            ORDER BY e.weight DESC, e.src ASC
            LIMIT ?
            """,
            [node, *meta_params, args.limit],
        ).fetchall()

        print(f"Nodo: {node}")
        print(f"In uscita ({len(out_rows)}):")
        for r in out_rows:
            print(f"  -> {r['path']} ({r['title']}, {r['tipo']}) [peso={r['weight']}]")
        print(f"In entrata ({len(in_rows)}):")
        for r in in_rows:
            print(f"  <- {r['path']} ({r['title']}, {r['tipo']}) [peso={r['weight']}]")

        if args.depth >= 2:
            hop1 = {r["path"] for r in out_rows} | {r["path"] for r in in_rows}
            bridges: Counter[str] = Counter()
            for mid in hop1:
                m_out = conn.execute(
                    f"SELECT e.dst FROM edges e JOIN files f ON f.path = e.dst WHERE e.src = ? {meta_filter}",
                    [mid, *meta_params],
                ).fetchall()
                m_in = conn.execute(
                    f"SELECT e.src FROM edges e JOIN files f ON f.path = e.src WHERE e.dst = ? {meta_filter}",
                    [mid, *meta_params],
                ).fetchall()
                for row in m_out:
                    p = row[0]
                    if p != node and p not in hop1:
                        bridges[p] += 1
                for row in m_in:
                    p = row[0]
                    if p != node and p not in hop1:
                        bridges[p] += 1
            print(f"Vicini a 2 salti (top {args.limit}):")
            for p, count in bridges.most_common(args.limit):
                info = conn.execute(
                    "SELECT title, tipo FROM files WHERE path = ?", (p,)
                ).fetchone()
                print(f"  ~> {p} ({info['title']}, {info['tipo']}) [ponti={count}]")
        return 0
    finally:
        conn.close()


def cmd_path(args: argparse.Namespace) -> int:
    conn = open_db(auto_rebuild=not args.no_auto_rebuild)
    try:
        src = resolve_node(conn, args.src)
        dst = resolve_node(conn, args.dst)
        if not src or not dst:
            print("Nodo sorgente o destinazione non trovato.", file=sys.stderr)
            return 1
        excluded: set[str] = set()
        if not args.include_meta:
            excluded.update(META_TYPES)
        if args.no_sessioni:
            excluded.add("session")

        allowed = {
            r["path"]
            for r in conn.execute("SELECT path, tipo FROM files").fetchall()
            if r["tipo"] not in excluded or r["path"] in {src, dst}
        }
        adj: dict[str, set[str]] = defaultdict(set)
        for r in conn.execute("SELECT src, dst FROM edges").fetchall():
            if r["src"] in allowed and r["dst"] in allowed:
                adj[r["src"]].add(r["dst"])
                adj[r["dst"]].add(r["src"])

        queue: deque[list[str]] = deque([[src]])
        visited = {src}
        found: list[str] | None = None
        while queue:
            cur_path = queue.popleft()
            last = cur_path[-1]
            if last == dst:
                found = cur_path
                break
            for nxt in sorted(adj.get(last, ())):
                if nxt not in visited:
                    visited.add(nxt)
                    queue.append([*cur_path, nxt])

        if not found:
            print(f"Nessun percorso trovato tra {src} e {dst}.")
            return 0
        print(f"Percorso ({len(found) - 1} salti):")
        for idx, p in enumerate(found):
            prefix = "  " if idx == 0 else "  -> "
            print(f"{prefix}{p}")
        return 0
    finally:
        conn.close()


def cmd_hubs(args: argparse.Namespace) -> int:
    conn = open_db(auto_rebuild=not args.no_auto_rebuild)
    try:
        deg: Counter[str] = Counter()
        for r in conn.execute("SELECT src, dst, weight FROM edges").fetchall():
            deg[r["src"]] += r["weight"]
            deg[r["dst"]] += r["weight"]
        rows = conn.execute("SELECT path, title, tipo FROM files").fetchall()
        items = []
        for r in rows:
            if not args.include_meta and r["tipo"] in META_TYPES:
                continue
            if args.tipo and r["tipo"] != args.tipo.lower():
                continue
            items.append((deg[r["path"]], r["path"], r["title"], r["tipo"]))
        items.sort(key=lambda x: (-x[0], x[1]))
        for score, path, title, tipo in items[: args.limit]:
            print(f"- [{score:3d}] {path} — {title} ({tipo})")
        return 0
    finally:
        conn.close()


def compute_ring_radius(
    islands: dict[str, list[str]], ring_ids: list[str], node_spacing: float
) -> float:
    if not ring_ids:
        return 0.0
    max_size = max((len(islands.get(k, ())) for k in ring_ids), default=1)
    n_islands = max(1, len(ring_ids))
    return round(
        max(
            1600.0,
            node_spacing * 1.25 * math.sqrt(max_size) * max(1.5, n_islands / 2.0),
        ),
        1,
    )


def layout_islands(
    islands: dict[str, list[str]],
    centers: dict[str, tuple[float, float]],
    adj: dict[str, set[str]],
    global_deg: dict[str, int],
    node_spacing: float = 260.0,
    island_spacings: dict[str, float] | None = None,
) -> dict[str, dict[str, float]]:
    """Algoritmo deterministico anti-sovrapposizione a spirale aurea con hub ancorato."""
    pin_nodes: dict[str, dict[str, float]] = {}
    golden_angle = math.pi * (3.0 - math.sqrt(5.0))

    for island_id, nodes in islands.items():
        if not nodes:
            continue
        spacing = float((island_spacings or {}).get(island_id, node_spacing))
        node_set = set(nodes)
        cx, cy = centers.get(island_id, (0.0, 0.0))

        ordered = sorted(
            nodes,
            key=lambda n: (
                -(2 * len(adj.get(n, set()) & node_set) + global_deg.get(n, 0)),
                n,
            ),
        )

        # Hub centrale (i == 0) ancorato a (cx, cy); gli altri su spirale aurea
        pos: dict[str, list[float]] = {}
        for i, n in enumerate(ordered):
            if i == 0:
                pos[n] = [cx, cy]
            else:
                r = spacing * 0.9 * math.sqrt(i)
                theta = i * golden_angle
                pos[n] = [cx + r * math.cos(theta), cy + r * math.sin(theta)]

        max_radius = max(spacing * 1.4, spacing * math.sqrt(len(ordered)) * 1.35)

        # 20 iterazioni di lieve attrazione verso adiacenti (hub fisso)
        for _ in range(20):
            for i in range(1, len(ordered)):
                n = ordered[i]
                internal = adj.get(n, set()) & node_set
                if internal:
                    ax = sum(pos[m][0] for m in internal) / len(internal)
                    ay = sum(pos[m][1] for m in internal) / len(internal)
                    pos[n][0] += (ax - pos[n][0]) * 0.05
                    pos[n][1] += (ay - pos[n][1]) * 0.05
                dx = pos[n][0] - cx
                dy = pos[n][1] - cy
                dist = math.hypot(dx, dy)
                if dist > max_radius and dist > 0:
                    scale = max_radius / dist
                    pos[n][0] = cx + dx * scale
                    pos[n][1] = cy + dy * scale

        # 80 iterazioni di repulsione anti-sovrapposizione con hub clearance (hub fisso)
        radii = {
            n: spacing * 0.48 + min(85.0, 2.4 * global_deg.get(n, 0))
            for n in ordered
        }
        for _ in range(80):
            moved = False
            for i in range(len(ordered)):
                a = ordered[i]
                pa = pos[a]
                ra = radii[a]
                for j in range(i + 1, len(ordered)):
                    b = ordered[j]
                    pb = pos[b]
                    dx = pb[0] - pa[0]
                    dy = pb[1] - pa[1]
                    dist = math.hypot(dx, dy)
                    min_dist = ra + radii[b]
                    if dist < min_dist - 1e-6:
                        moved = True
                        if dist < 1e-6:
                            angle = (i + j + 1) * golden_angle
                            ux, uy = math.cos(angle), math.sin(angle)
                            overlap = min_dist
                        else:
                            ux, uy = dx / dist, dy / dist
                            overlap = min_dist - dist
                        if i == 0:
                            pb[0] += ux * overlap
                            pb[1] += uy * overlap
                        else:
                            push = overlap * 0.5
                            pa[0] -= ux * push
                            pa[1] -= uy * push
                            pb[0] += ux * push
                            pb[1] += uy * push
            if not moved:
                break

        for n in ordered:
            pin_nodes[n] = {
                "x": round(pos[n][0], 1),
                "y": round(pos[n][1], 1),
            }

    return pin_nodes


def density_graph_options(
    base_opts: dict[str, Any], density: str, search: str
) -> dict[str, Any]:
    """Costruisce engineOptions con whitelist esatta delle sole 18 chiavi Extended Graph."""
    base_colors = base_opts.get("colorGroups", [])
    opts: dict[str, Any] = {
        "colorGroups": list(base_colors) if isinstance(base_colors, list) else [],
        "search": search,
        "hideUnresolved": False,
        "showAttachments": False,
        "showOrphans": False,
        "showTags": False,
        "localBacklinks": True,
        "localForelinks": True,
        "localInterlinks": False,
        "localJumps": 1,
        "lineSizeMultiplier": 0.7,
        "nodeSizeMultiplier": 1.7,
        "showArrow": False,
        "textFadeMultiplier": 0,
        "centerStrength": 0.08,
        "linkDistance": 140,
        "linkStrength": 0.35,
        "repelStrength": 18,
    }
    if density == "free":
        for k in (
            "nodeSizeMultiplier",
            "lineSizeMultiplier",
            "textFadeMultiplier",
            "centerStrength",
            "repelStrength",
            "linkStrength",
            "linkDistance",
        ):
            if k in base_opts:
                opts[k] = base_opts[k]
        opts["showOrphans"] = False
    elif density == "dense":
        opts["nodeSizeMultiplier"] = 1.6
        opts["lineSizeMultiplier"] = 0.62
        opts["textFadeMultiplier"] = -0.3
        opts["centerStrength"] = 0.0
        opts["repelStrength"] = 2
        opts["linkStrength"] = 0.05
        opts["linkDistance"] = 250
        opts["showOrphans"] = False
    elif density == "medium":
        opts["nodeSizeMultiplier"] = 1.75
        opts["lineSizeMultiplier"] = 0.78
        opts["textFadeMultiplier"] = -0.7
        opts["centerStrength"] = 0.0
        opts["repelStrength"] = 2
        opts["linkStrength"] = 0.05
        opts["linkDistance"] = 250
        opts["showOrphans"] = False
    else:  # focus
        opts["nodeSizeMultiplier"] = 1.95
        opts["lineSizeMultiplier"] = 0.85
        opts["textFadeMultiplier"] = -1.7
        opts["centerStrength"] = 0.0
        opts["repelStrength"] = 2
        opts["linkStrength"] = 0.05
        opts["linkDistance"] = 250
        opts["showOrphans"] = True
    return {k: opts[k] for k in VALID_ENGINE_OPTION_KEYS}


def ring_centers(ids: list[str], radius: float) -> dict[str, tuple[float, float]]:
    if not ids:
        return {}
    if len(ids) == 1:
        return {ids[0]: (0.0, 0.0)}
    centers: dict[str, tuple[float, float]] = {}
    for i, item in enumerate(ids):
        angle = (2.0 * math.pi * i) / len(ids) - (math.pi / 2.0)
        centers[item] = (round(radius * math.cos(angle), 1), round(radius * math.sin(angle), 1))
    return centers


def build_state_obj(
    state_id: str,
    name: str,
    pin_nodes: dict[str, dict[str, float]],
    base_graph_opts: dict[str, Any],
    density: str,
    search: str,
    color_groups: list[dict[str, Any]] | None = None,
    engine_overrides: dict[str, Any] | None = None,
    collapsed_legend_rows: list[str] | None = None,
) -> dict[str, Any]:
    g_opts = density_graph_options(base_graph_opts, density, search)
    if color_groups is not None:
        g_opts["colorGroups"] = color_groups
    if engine_overrides:
        for k, v in engine_overrides.items():
            if k in VALID_ENGINE_OPTION_KEYS:
                g_opts[k] = v
    g_opts = {k: g_opts[k] for k in VALID_ENGINE_OPTION_KEYS}
    return {
        "id": state_id,
        "name": name,
        "pinNodes": pin_nodes,
        "toggleTypes": {},
        "logicTypes": {},
        "collapsedLegendRows": list(collapsed_legend_rows or []),
        "enableLayers": False,
        "currentLayerLevel": 0,
        "engineOptions": g_opts,
    }


def sync_islands(
    vault_root: Path = VAULT_ROOT,
    db_path: Path = DB_PATH,
    config_path: Path | None = None,
) -> int:
    eg_path = vault_root / ".obsidian" / "plugins" / "extended-graph" / "data.json"
    graph_path = vault_root / ".obsidian" / "graph.json"
    if not eg_path.is_file() or not graph_path.is_file():
        print(
            "[INFO] Extended Graph / .obsidian/graph.json not present: sync-islands skipped."
        )
        return 0

    config = load_optional_config(config_path)
    conn = open_db(auto_rebuild=True, vault_root=vault_root, db_path=db_path, config_path=config_path)
    try:
        files_rows = conn.execute("SELECT * FROM files").fetchall()
        files = {r["path"]: dict(r) for r in files_rows}
        tags_by_file: dict[str, set[str]] = defaultdict(set)
        for r in conn.execute("SELECT path, tag FROM file_tags").fetchall():
            tags_by_file[r["path"]].add(r["tag"])
        adj: dict[str, set[str]] = defaultdict(set)
        global_deg: Counter[str] = Counter()
        for r in conn.execute("SELECT src, dst, weight FROM edges").fetchall():
            adj[r["src"]].add(r["dst"])
            adj[r["dst"]].add(r["src"])
            global_deg[r["src"]] += r["weight"]
            global_deg[r["dst"]] += r["weight"]
    finally:
        conn.close()

    graph_json = json.loads(graph_path.read_text(encoding="utf-8"))
    eg_data = json.loads(eg_path.read_text(encoding="utf-8"))
    default_collapsed = detect_default_collapsed_legend_rows(config, eg_data)

    base_colors = graph_json.get("colorGroups", [])
    color_by_tag: dict[str, dict[str, Any]] = {}
    for cg in base_colors:
        q = str(cg.get("query", ""))
        m = re.search(r"tag:#([a-z0-9_/-]+)", q)
        if m:
            color_by_tag[m.group(1)] = cg.get("color", {"a": 1, "rgb": 9807270})

    non_meta = [p for p, info in files.items() if info["tipo"] not in META_TYPES]
    states_with_order: list[tuple[int, dict[str, Any]]] = []
    lore_types = {"cosmologie", "geographie", "region", "societe", "rumeur", "coutume", "festival", "evenement", "loi", "mandat", "faction", "calendrier", "chronologie"}

    # 1. Zone Bipartite — Per Tipologia
    if non_meta:
        type_groups: dict[str, list[str]] = defaultdict(list)
        for p in non_meta:
            t = files[p]["tipo"]
            if t in lore_types and t not in {"faction", "region"}:
                type_groups["lore"].append(p)
            else:
                type_groups[t].append(p)
        ring_ids = sorted(type_groups.keys())
        rad = compute_ring_radius(type_groups, ring_ids, 250.0)
        centers = ring_centers(ring_ids, rad)
        pins = layout_islands(type_groups, centers, adj, global_deg, node_spacing=250.0)
        states_with_order.append(
            (
                10,
                build_state_obj(
                    "zone-tipologia",
                    "Zone Bipartite — Per Tipologia",
                    pins,
                    graph_json,
                    "dense",
                    COMPACT_QUERY,
                    collapsed_legend_rows=default_collapsed,
                ),
            )
        )

    # 2. Arcipelago — Geografico (Macro-aree & Piani)
    area_groups: dict[str, list[str]] = defaultdict(list)
    for p in non_meta:
        info = files[p]
        if info["tipo"] == "pj":
            area_groups["party"].append(p)
        elif info["area"]:
            area_groups[info["area"]].append(p)
        else:
            area_groups["trasversali"].append(p)
    if len(area_groups) >= 2:
        ring_ids = [k for k in sorted(area_groups.keys()) if k not in {"party", "trasversali"}]
        rad = compute_ring_radius(area_groups, ring_ids, 260.0)
        centers = ring_centers(ring_ids, rad)
        centers["party"] = (0.0, -420.0)
        centers["trasversali"] = (0.0, 420.0)
        pins = layout_islands(area_groups, centers, adj, global_deg, node_spacing=260.0)
        states_with_order.append(
            (
                20,
                build_state_obj(
                    "arcipelago-geografico",
                    "Arcipelago — Geografico (Macro-aree & Piani)",
                    pins,
                    graph_json,
                    "dense",
                    COMPACT_QUERY,
                    collapsed_legend_rows=default_collapsed,
                ),
            )
        )

    # 3. Geopolitica — Fazioni & Macro-aree
    factions = [p for p in non_meta if files[p]["tipo"] == "faction"]
    regions = [p for p in non_meta if files[p]["tipo"] in {"region", "geographie"}]
    if factions and regions:
        geo_islands = {"fazioni": factions, "macro-aree": regions}
        geo_centers = {"fazioni": (-1100.0, 0.0), "macro-aree": (1100.0, 0.0)}
        pins = layout_islands(geo_islands, geo_centers, adj, global_deg, node_spacing=300.0)
        states_with_order.append(
            (
                30,
                build_state_obj(
                    "geopolitica-fazioni-aree",
                    "Geopolitica — Fazioni & Macro-aree",
                    pins,
                    graph_json,
                    "focus",
                    "tag:#type/faction OR tag:#type/region OR tag:#type/geographie",
                    collapsed_legend_rows=default_collapsed,
                ),
            )
        )

    # 4. Rete — Solo Fazioni
    if factions:
        pins = layout_islands({"fazioni": factions}, {"fazioni": (0.0, 0.0)}, adj, global_deg, node_spacing=320.0)
        states_with_order.append(
            (
                40,
                build_state_obj(
                    "rete-solo-fazioni",
                    "Rete — Solo Fazioni",
                    pins,
                    graph_json,
                    "focus",
                    "tag:#type/faction",
                    collapsed_legend_rows=default_collapsed,
                ),
            )
        )

    # 5. Focus — Trame Attive
    plot_by_node: dict[str, list[str]] = defaultdict(list)
    for p in non_meta:
        for t in tags_by_file[p]:
            if t.startswith("intrigue/"):
                plot_by_node[p].append(t)
    if plot_by_node:
        plot_islands: dict[str, list[str]] = defaultdict(list)
        all_plot_tags: set[str] = set()
        for p, ptags in plot_by_node.items():
            if len(ptags) > 1:
                plot_islands["ponte"].append(p)
            else:
                plot_islands[ptags[0]].append(p)
            all_plot_tags.update(ptags)
        ring_plots = sorted(k for k in plot_islands.keys() if k != "ponte")
        rad = compute_ring_radius(plot_islands, ring_plots, 280.0)
        centers = ring_centers(ring_plots, rad)
        centers["ponte"] = (0.0, 0.0)
        pins = layout_islands(plot_islands, centers, adj, global_deg, node_spacing=280.0)
        plot_colors = [
            {
                "query": f"tag:#{t}",
                "color": color_by_tag.get(t, {"a": 1, "rgb": hex_to_rgb(COLOR_PALETTE[i % len(COLOR_PALETTE)])}),
            }
            for i, t in enumerate(sorted(all_plot_tags))
        ]
        plot_search = " OR ".join(f"tag:#{t}" for t in sorted(all_plot_tags))
        states_with_order.append(
            (
                50,
                build_state_obj(
                    "focus-trame-attive",
                    "Focus — Trame Attive",
                    pins,
                    graph_json,
                    "medium",
                    plot_search,
                    color_groups=plot_colors,
                    collapsed_legend_rows=default_collapsed,
                ),
            )
        )

    # 6. Focus — PG & Costellazioni (search allineata a pinNodes)
    pg_tags = sorted({t for p in non_meta for t in tags_by_file[p] if t.startswith("pj/")})
    pg_pool = [
        p
        for p in non_meta
        if files[p]["tipo"] in {"pj", "session"}
        or any(t.startswith("pj/") for t in tags_by_file[p])
    ]
    if pg_pool:
        pg_islands: dict[str, list[str]] = defaultdict(list)
        for p in pg_pool:
            if files[p]["tipo"] == "session":
                pg_islands["sessioni"].append(p)
            elif files[p]["tipo"] == "pj":
                pg_islands[files[p]["title"] or Path(p).stem].append(p)
            else:
                pt = sorted(t for t in tags_by_file[p] if t.startswith("pj/"))
                if len(pt) == 1:
                    pg_islands[pt[0]].append(p)
                else:
                    pg_islands["condivisi"].append(p)
        ring_ids = sorted(k for k in pg_islands.keys() if k not in {"sessioni", "condivisi"})
        rad = compute_ring_radius(pg_islands, ring_ids, 280.0)
        centers = ring_centers(ring_ids, rad)
        if "sessioni" in pg_islands:
            centers["sessioni"] = (0.0, -320.0)
        if "condivisi" in pg_islands:
            centers["condivisi"] = (0.0, 320.0)
        pins = layout_islands(pg_islands, centers, adj, global_deg, node_spacing=280.0)
        pg_search_terms = ["tag:#type/pj", "tag:#type/session"]
        pg_search_terms.extend(f"tag:#{t}" for t in pg_tags)
        states_with_order.append(
            (
                60,
                build_state_obj(
                    "focus-pg-costellazioni",
                    "Focus — PG & Costellazioni",
                    pins,
                    graph_json,
                    "medium",
                    " OR ".join(pg_search_terms),
                    collapsed_legend_rows=default_collapsed,
                ),
            )
        )

    # 7. Focus — Campagna Attiva (search allineata a pinNodes)
    camp_counts: Counter[str] = Counter()
    for p in non_meta:
        if files[p]["campagna"]:
            camp_counts[slugify_simple(files[p]["campagna"])] += 1
        for t in tags_by_file[p]:
            if t.startswith("campagne/"):
                camp_counts[t.split("/", 1)[1]] += 1
    if camp_counts:
        main_camp = camp_counts.most_common(1)[0][0]
        camp_tag = f"campagne/{main_camp}"
        camp_nodes = [
            p
            for p in non_meta
            if camp_tag in tags_by_file[p]
            or (files[p]["campagna"] and slugify_simple(files[p]["campagna"]) == main_camp)
        ]
        if camp_nodes:
            camp_islands: dict[str, list[str]] = defaultdict(list)
            for p in camp_nodes:
                camp_islands[files[p]["tipo"]].append(p)
            ring_ids = sorted(camp_islands.keys())
            rad = compute_ring_radius(camp_islands, ring_ids, 270.0)
            centers = ring_centers(ring_ids, rad)
            pins = layout_islands(camp_islands, centers, adj, global_deg, node_spacing=270.0)
            states_with_order.append(
                (
                    70,
                    build_state_obj(
                        "focus-campagna-attiva",
                        f"Focus — Campagna ({main_camp})",
                        pins,
                        graph_json,
                        "medium",
                        f"tag:#{camp_tag}",
                        collapsed_legend_rows=default_collapsed,
                    ),
                )
            )

    # 8. Arcipelago — Lore, Diritto & Istituzioni (search allineata a pinNodes)
    lore_islands: dict[str, list[str]] = defaultdict(list)
    present_lore_types: set[str] = set()
    for p in non_meta:
        t = files[p]["tipo"]
        if t in lore_types:
            lore_islands[t].append(p)
            present_lore_types.add(t)
    if lore_islands:
        ring_ids = sorted(lore_islands.keys())
        rad = compute_ring_radius(lore_islands, ring_ids, 250.0)
        centers = ring_centers(ring_ids, rad)
        pins = layout_islands(lore_islands, centers, adj, global_deg, node_spacing=250.0)
        lore_search = " OR ".join(f"tag:#type/{t}" for t in sorted(present_lore_types))
        states_with_order.append(
            (
                80,
                build_state_obj(
                    "arcipelago-lore-istituzioni",
                    "Arcipelago — Lore, Diritto & Istituzioni",
                    pins,
                    graph_json,
                    "dense",
                    lore_search,
                    collapsed_legend_rows=default_collapsed,
                ),
            )
        )

    # 9. Focus — Solo Segreti DM (search allineata a pinNodes)
    secrets = [p for p in non_meta if ("connaissance/mj-seul" in tags_by_file[p] or "connaissance/mj-uniquement" in tags_by_file[p])]
    if secrets:
        pins = layout_islands({"segreti": secrets}, {"segreti": (0.0, 0.0)}, adj, global_deg, node_spacing=300.0)
        states_with_order.append(
            (
                90,
                build_state_obj(
                    "focus-segreti-dm",
                    "Focus — Solo Segreti DM",
                    pins,
                    graph_json,
                    "focus",
                    "tag:#connaissance/mj-seul OR tag:#connaissance/mj-uniquement",
                    collapsed_legend_rows=default_collapsed,
                ),
            )
        )

    # 10. Stato di sistema protetto: default-vault (fisica libera)
    default_vault_state = build_state_obj(
        "default-vault",
        "Default Vault — Fisica Libera",
        {},
        graph_json,
        "free",
        COMPACT_QUERY,
        collapsed_legend_rows=default_collapsed,
    )
    states_with_order.append((100, default_vault_state))

    # Override / aggiunte custom
    custom_states = config.get("states", [])
    if isinstance(custom_states, list):
        replace_defaults = bool(config.get("replace_default_states", False))
        by_id = {} if (replace_defaults and custom_states) else {st["id"]: (ord_num, st) for ord_num, st in states_with_order}
        for idx, cst in enumerate(custom_states):
            if not isinstance(cst, dict) or not cst.get("id"):
                continue
            cid = str(cst["id"])
            cname = str(cst.get("name", cid))
            csearch = str(cst.get("search", COMPACT_QUERY))
            cdensity = str(cst.get("density", "medium"))
            cspacing = float(cst.get("node_spacing", 260.0))
            corder = int(cst.get("order", 5 + idx))
            c_engine_overrides = cst.get("engineOptions") if isinstance(cst.get("engineOptions"), dict) else None
            c_collapsed = cst.get("collapsedLegendRows") if isinstance(cst.get("collapsedLegendRows"), list) else default_collapsed

            include_types = {str(x).lower() for x in cst.get("include_types", [])} if isinstance(cst.get("include_types"), list) else set()
            exclude_types = {str(x).lower() for x in cst.get("exclude_types", [])} if isinstance(cst.get("exclude_types"), list) else set()
            state_pool = [
                p
                for p in non_meta
                if (not include_types or files[p]["tipo"] in include_types)
                and (files[p]["tipo"] not in exclude_types)
            ]

            raw_islands = [isl for isl in cst.get("islands", []) if isinstance(isl, dict) and isl.get("id")]
            normal_islands = [isl for isl in raw_islands if not isl.get("fallback")]
            fallback_islands = [isl for isl in raw_islands if isl.get("fallback")]

            islands_map: dict[str, list[str]] = defaultdict(list)
            centers_map: dict[str, tuple[float, float]] = {}
            spacings_map: dict[str, float] = {}
            c_colors: list[dict[str, Any]] = []
            assigned_custom: set[str] = set()

            for isl in [*normal_islands, *fallback_islands]:
                iid = str(isl["id"])
                ctr = isl.get("center", [0, 0])
                if isinstance(ctr, list) and len(ctr) == 2:
                    centers_map[iid] = (float(ctr[0]), float(ctr[1]))
                if isl.get("node_spacing") is not None:
                    spacings_map[iid] = float(isl["node_spacing"])
                rules = isl.get("rules", {}) if isinstance(isl.get("rules"), dict) else {}
                r_tipi = {str(x).lower() for x in rules.get("type", [])}
                r_areas = {str(x).lower() for x in (rules.get("zone") or rules.get("area") or [])}
                r_tags = {normalize_tag(x) for x in rules.get("tag", [])}
                r_paths = [str(x) for x in rules.get("path_contains", [])]
                r_tomi = {str(x) for x in rules.get("tomo", [])}

                if isl.get("fallback"):
                    for p in state_pool:
                        if p not in assigned_custom:
                            islands_map[iid].append(p)
                            assigned_custom.add(p)
                else:
                    for p in state_pool:
                        if p in assigned_custom:
                            continue
                        info = files[p]
                        match = False
                        if r_tipi and info["tipo"] in r_tipi:
                            match = True
                        if r_areas and info["area"].lower() in r_areas:
                            match = True
                        if r_tags and (tags_by_file[p] & r_tags):
                            match = True
                        if r_paths and any(sub in p for sub in r_paths):
                            match = True
                        if r_tomi and info["tomo"] in r_tomi:
                            match = True
                        if match:
                            islands_map[iid].append(p)
                            assigned_custom.add(p)

                if isl.get("color"):
                    color_obj = {"a": 1, "rgb": hex_to_rgb(str(isl["color"]))}
                    if isl.get("color_query"):
                        c_colors.append({"query": str(isl["color_query"]), "color": color_obj})
                    elif r_tags:
                        for tg in sorted(r_tags):
                            c_colors.append({"query": f"tag:#{tg}", "color": color_obj})
                    elif r_paths:
                        q = " OR ".join(f'path:"{rp}"' for rp in r_paths)
                        c_colors.append({"query": q, "color": color_obj})
                    elif r_tipi:
                        q = " OR ".join(f"tag:#type/{rt}" for rt in sorted(r_tipi))
                        c_colors.append({"query": q, "color": color_obj})
                    elif r_areas:
                        q = " OR ".join(f'[zone:"{ra}"]' for ra in sorted(r_areas))
                        c_colors.append({"query": q, "color": color_obj})
                    elif islands_map[iid]:
                        q = " OR ".join(f'path:"{np}"' for np in sorted(islands_map[iid]))
                        c_colors.append({"query": q, "color": color_obj})

            pins = layout_islands(
                islands_map,
                centers_map,
                adj,
                global_deg,
                node_spacing=cspacing,
                island_spacings=spacings_map,
            )
            by_id[cid] = (
                corder,
                build_state_obj(
                    cid,
                    cname,
                    pins,
                    graph_json,
                    cdensity,
                    csearch,
                    color_groups=c_colors or None,
                    engine_overrides=c_engine_overrides,
                    collapsed_legend_rows=c_collapsed,
                ),
            )

        if "default-vault" not in by_id:
            by_id["default-vault"] = (1000, default_vault_state)
        states_with_order = list(by_id.values())

    states_with_order.sort(key=lambda pair: (pair[0], pair[1]["id"]))
    final_states = [st for _, st in states_with_order]

    eg_data["states"] = final_states
    eg_data["backupGraphOptions"] = graph_json
    eg_data["maxNodes"] = max(500, len(files) * 2)
    eg_data["usePropertiesForName"] = ["titre", "pj"]
    eg_data["showOnlyFileName"] = True
    eg_data["noExtension"] = True
    eg_data["addBackgroundToName"] = True
    eg_data["showNamesWhenNeighborHighlighted"] = True
    eg_data["focusScaleFactor"] = 1.8
    eg_data["zoomFactor"] = 2
    eg_data["highlightOpenNodes"] = True
    eg_data["showPinIcon"] = False
    if config.get("startingStateID"):
        eg_data["startingStateID"] = str(config["startingStateID"])
    elif final_states and not eg_data.get("startingStateID"):
        eg_data["startingStateID"] = final_states[0]["id"]

    eg_path.write_text(json.dumps(eg_data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Extended Graph synced: {len(final_states)} states -> {eg_path}")
    return 0


def cmd_sync_islands(args: argparse.Namespace) -> int:
    cfg = Path(args.config) if args.config else None
    return sync_islands(config_path=cfg)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Indice locale deterministico SQLite FTS5 + Grafo (DMs_Companion)"
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_build = sub.add_parser("build", help="Ricostruisci vault_index.db")
    p_build.add_argument("--sync-islands", action="store_true")
    p_build.add_argument("--config", default=None)
    p_build.set_defaults(func=cmd_build)

    p_status = sub.add_parser("status", help="Stato freschezza e metriche indice")
    p_status.set_defaults(func=cmd_status)

    p_search = sub.add_parser("search", help="Ricerca full-text BM25 per sezione")
    p_search.add_argument("query")
    p_search.add_argument("--type", dest="tipo")
    p_search.add_argument("--tome", dest="tomo")
    p_search.add_argument("--zone", dest="area")
    p_search.add_argument("--statut", dest="stato")
    p_search.add_argument("--tag")
    p_search.add_argument("--mj-seul", dest="solo_master", action="store_true")
    p_search.add_argument("--sans-secrets", dest="no_segreti", action="store_true")
    p_search.add_argument("--inclure-bible", dest="include_bibbia", action="store_true")
    p_search.add_argument("--limit", type=int, default=15)
    p_search.add_argument("--no-auto-rebuild", action="store_true")
    p_search.set_defaults(func=cmd_search)

    p_filter = sub.add_parser("filter", help="Filtri strutturali su YAML/badge/tag/lacune")
    p_filter.add_argument("--type", dest="tipo")
    p_filter.add_argument("--tome", dest="tomo")
    p_filter.add_argument("--zone", dest="area")
    p_filter.add_argument("--statut", dest="stato")
    p_filter.add_argument("--tag", action="append")
    p_filter.add_argument("--lacune", action="store_true")
    p_filter.add_argument("--non-valides", dest="non_convalidati", action="store_true")
    p_filter.add_argument("--modifies-post-audit", dest="modificati_post_audit", action="store_true")
    p_filter.add_argument("--mj-seul", dest="solo_master", action="store_true")
    p_filter.add_argument("--limit", type=int, default=50)
    p_filter.add_argument("--no-auto-rebuild", action="store_true")
    p_filter.set_defaults(func=cmd_filter)

    p_nb = sub.add_parser("neighbors", help="Collegamenti in entrata/uscita pesati e a 2 salti")
    p_nb.add_argument("node")
    p_nb.add_argument("--depth", type=int, choices=(1, 2), default=1)
    p_nb.add_argument("--include-meta", action="store_true")
    p_nb.add_argument("--limit", type=int, default=20)
    p_nb.add_argument("--no-auto-rebuild", action="store_true")
    p_nb.set_defaults(func=cmd_neighbors)

    p_path = sub.add_parser("path", help="Percorso piu breve BFS tra due nodi")
    p_path.add_argument("src")
    p_path.add_argument("dst")
    p_path.add_argument("--sans-sessions", dest="no_sessioni", action="store_true")
    p_path.add_argument("--include-meta", action="store_true")
    p_path.add_argument("--no-auto-rebuild", action="store_true")
    p_path.set_defaults(func=cmd_path)

    p_hubs = sub.add_parser("hubs", help="Nodi piu centrali del grafo")
    p_hubs.add_argument("--type", dest="tipo")
    p_hubs.add_argument("--include-meta", action="store_true")
    p_hubs.add_argument("--limit", type=int, default=20)
    p_hubs.add_argument("--no-auto-rebuild", action="store_true")
    p_hubs.set_defaults(func=cmd_hubs)

    p_sync = sub.add_parser("sync-islands", help="Sincronizza stati ad isole in Extended Graph")
    p_sync.add_argument("--config", default=None)
    p_sync.set_defaults(func=cmd_sync_islands)

    return parser


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    parser = build_parser()
    args = parser.parse_args(argv)
    return int(args.func(args))


if __name__ == "__main__":
    sys.exit(main())
