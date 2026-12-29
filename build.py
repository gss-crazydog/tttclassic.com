#!/usr/bin/env python3
"""Build the static tttclassic.com website from Markdown sources in content/.

Usage:
    python build.py [--source content] [--output _site]

Zero external dependencies (Python 3.9+ stdlib only).
"""

from __future__ import annotations

import argparse
import hashlib
import html
import json
import re
import shutil
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Optional, Tuple


SITE_URL = "https://tttclassic.com"
STEAM_STORE_URL = "https://store.steampowered.com/app/4570530/"
STEAM_WORKSHOP_URL = "https://steamcommunity.com/app/4570530/workshop/"
DISCORD_URL = "https://discord.gg/MV4PawNZDn"
ICON_IMG = '<img class="ttt-icon" src="assets/icon_ttt.png" alt="" width="16" height="16">'


@dataclass(frozen=True)
class GuideMeta:
    slug: str
    title: str
    short_title: str
    description: str


GUIDES: List[GuideMeta] = [
    GuideMeta(
        slug="commands",
        title="TTT Classic Settings and Commands",
        short_title="Settings & Commands",
        description="Complete reference for server CVars, client CVars, console commands, karma, voting, bots, and admin tools.",
    ),
    GuideMeta(
        slug="dedicated_server",
        title="How to Host a TTT Classic Dedicated Server",
        short_title="Dedicated Server",
        description="Install, configure, launch, update, and open firewall ports for a TTT Classic dedicated server with SteamCMD.",
    ),
    GuideMeta(
        slug="mapping",
        title="TTT Classic Mapping",
        short_title="Mapping",
        description="Entity reference, keyvalues, spawnflags, I/O, map-specific files, and conventions for GoldSrc TTT maps.",
    ),
    GuideMeta(
        slug="jack_setup",
        title="How to Set Up J.A.C.K. / Hammer for TTT Classic",
        short_title="J.A.C.K. Setup",
        description="Step-by-step setup for J.A.C.K. (and Hammer): game profile, FGDs, directories, WAD textures, build tools, and your first map.",
    ),
    GuideMeta(
        slug="entity_menu",
        title="Entity Menu System",
        short_title="Entity Menu",
        description="Place, modify, and remove map entities in-game without recompiling, plus the maps/<map>_ttt.vdf format.",
    ),
    GuideMeta(
        slug="workshop",
        title="TTT Classic Workshop",
        short_title="Workshop",
        description="Browse, subscribe, create, and upload Workshop addons, content folder structure, and server requirements.",
    ),
    GuideMeta(
        slug="player_models",
        title="TTT Classic Custom Player Models and Skins",
        short_title="Player Models & Skins",
        description="Create custom skins, configure info.txt and player colors, set server defaults, and import player models.",
    ),
    GuideMeta(
        slug="lua_weapons",
        title="TTT Classic Lua Weapons",
        short_title="Lua Weapons",
        description="Make your own weapons with a Lua script: the definition, hooks, projectiles, damage, effects, and Workshop publishing.",
    ),
]

GUIDE_BY_FILE: Dict[str, GuideMeta] = {f"{g.slug}.html": g for g in GUIDES}

PRIVACY_DOCS: List[GuideMeta] = [
    GuideMeta(
        slug="privacy",
        title="TTT Classic Privacy Policy",
        short_title="Privacy Policy",
        description="What data TTT Classic can send to its developers, what it does not send, and your choices.",
    ),
    GuideMeta(
        slug="diagnostics",
        title="Diagnostic Data",
        short_title="Diagnostic Data",
        description="Every metric, log line, attribute, and report TTT Classic can send when diagnostic data is enabled.",
    ),
]


def slugify(text: str) -> str:
    s = text.lower().strip()
    s = re.sub(r"[^a-z0-9]+", "-", s)
    return s.strip("-") or "section"


def ordered_section_files(folder: Path) -> List[Path]:
    """Return a guide's section files in the order listed in its _order.txt."""
    order_path = folder / "_order.txt"
    if not order_path.is_file():
        raise SystemExit(f"error: {order_path} is missing")
    names = [
        line.strip()
        for line in order_path.read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.strip().startswith("#")
    ]
    errors: List[str] = []
    seen: set = set()
    for name in names:
        if name in seen:
            errors.append(f"'{name}' is listed more than once")
        seen.add(name)
        if not (folder / f"{name}.md").is_file():
            errors.append(f"'{name}' is listed but {name}.md does not exist")
    for path in sorted(folder.glob("*.md")):
        if path.stem not in seen:
            errors.append(f"{path.name} is not listed")
    if errors:
        raise SystemExit(f"error: {order_path}:\n  " + "\n  ".join(errors))
    return [folder / f"{name}.md" for name in names]


def cache_bust(output_dir: Path, rel_path: str) -> str:
    disk = output_dir / rel_path
    if not disk.exists():
        return rel_path
    digest = hashlib.sha256(disk.read_bytes()).hexdigest()[:8]
    return f"{rel_path}?v={digest}"


def image_size(path: Path) -> Optional[Tuple[int, int]]:
    """Read width and height from a PNG or JPEG file header."""
    if not path.exists():
        return None
    data = path.read_bytes()
    if data[:8] == b"\x89PNG\r\n\x1a\n":
        return int.from_bytes(data[16:20], "big"), int.from_bytes(data[20:24], "big")
    if data[:2] == b"\xff\xd8":
        i = 2
        while i + 9 < len(data):
            if data[i] != 0xFF:
                i += 1
                continue
            marker = data[i + 1]
            length = int.from_bytes(data[i + 2 : i + 4], "big")
            if 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
                return int.from_bytes(data[i + 7 : i + 9], "big"), int.from_bytes(
                    data[i + 5 : i + 7], "big"
                )
            i += 2 + length
    return None


def strip_markdown_to_plain(text: str) -> str:
    s = re.sub(r"```.*?```", " ", text, flags=re.S)
    s = re.sub(r"!\[([^\]]*)\]\([^)]+\)", r" \1 ", s)
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r" \1 ", s)
    s = re.sub(r"(?<!\w)_+|_+(?!\w)", " ", s)
    s = re.sub(r"[#*`~>|]", " ", s)
    s = re.sub(r"\s+", " ", s)
    return s.strip()


def split_table_row(line: str) -> List[str]:
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|") and not s.endswith(r"\|"):
        s = s[:-1]
    cells: List[str] = []
    buf: List[str] = []
    i = 0
    while i < len(s):
        if s[i] == "\\" and i + 1 < len(s) and s[i + 1] == "|":
            buf.append("|")
            i += 2
        elif s[i] == "|":
            cells.append("".join(buf).strip())
            buf = []
            i += 1
        else:
            buf.append(s[i])
            i += 1
    cells.append("".join(buf).strip())
    return cells


def is_table_sep(line: str) -> bool:
    s = line.strip()
    if "|" not in s:
        return False
    parts = split_table_row(s)
    return bool(parts) and all(re.match(r"^:?-{3,}:?$", p.strip()) for p in parts)


@dataclass
class IndexEntry:
    id: str
    title: str
    text: str
    kind: str  # "heading" or "entry"


class MarkdownRenderer:
    """Minimal, self-contained GFM-subset Markdown renderer for TTT Classic guides."""

    def __init__(self, section_id: str, output_dir: Path) -> None:
        self.section_id = section_id
        self.output_dir = output_dir
        self._sub_ids: Dict[str, int] = {}
        self.entries: List[IndexEntry] = []
        self._heading_texts: List[Tuple[str, str, List[str]]] = []

    def _unique_sub_id(self, title: str) -> str:
        base = f"{self.section_id}--{slugify(title)}"
        count = self._sub_ids.get(base, 0) + 1
        self._sub_ids[base] = count
        return base if count == 1 else f"{base}-{count}"

    def _append_heading_text(self, text: str) -> None:
        if self._heading_texts and text:
            self._heading_texts[-1][2].append(text)

    def render_figure(self, src: str, caption: str) -> str:
        disk = self.output_dir / src
        safe_src = html.escape(src)
        safe_cap = html.escape(caption)
        if not disk.exists():
            return (
                '<figure class="guide-figure guide-figure--missing">'
                '<div class="missing-img-box">'
                '<span class="missing-img-label">Screenshot</span>'
                f"<code>{safe_src}</code>"
                "</div>"
                "</figure>"
            )
        size = image_size(disk)
        dims = f' width="{size[0]}" height="{size[1]}"' if size else ""
        cap_html = f"<figcaption>{safe_cap}</figcaption>" if caption else ""
        return (
            '<figure class="guide-figure">'
            f'<a class="figure-zoom" href="{safe_src}" aria-label="Show full size">'
            f'<img src="{safe_src}" alt="{safe_cap}"{dims} loading="lazy"></a>'
            f"{cap_html}</figure>"
        )

    def render_inline(self, text: str, allow_br: bool = False) -> str:
        placeholders: Dict[str, str] = {}
        counter = [0]

        def store(frag: str) -> str:
            counter[0] += 1
            tok = f"@@MDINL{counter[0]}@@"
            placeholders[tok] = frag
            return tok

        # Protect inline code spans first (double or single backticks).
        def rep_code(m: re.Match[str]) -> str:
            code = m.group(2).strip() if len(m.group(1)) > 1 else m.group(2)
            return store(f'<code class="inline-literal">{html.escape(code, quote=False)}</code>')

        text = re.sub(r"(``)(.+?)\1", rep_code, text)
        text = re.sub(r"(`)([^`\n]+?)\1", rep_code, text)

        # Protect explicit <br> in table cells if requested.
        if allow_br:
            text = re.sub(r"<br\s*/?>", lambda _: store("<br>"), text, flags=re.I)

        # Protect <u>...</u> inline underline tags.
        text = re.sub(
            r"<u>(.*?)</u>",
            lambda m: store(f"<u>{self.render_inline(m.group(1))}</u>"),
            text,
            flags=re.I,
        )

        # Protect inline links [label](url)
        def rep_link(m: re.Match[str]) -> str:
            label = html.escape(m.group(1), quote=False)
            href = m.group(2).strip()
            safe_href = html.escape(href, quote=True)
            if href.startswith(("http://", "https://")):
                return store(f'<a href="{safe_href}" target="_blank" rel="noopener">{label}</a>')
            return store(f'<a href="{safe_href}">{label}</a>')

        text = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", rep_link, text)

        # Protect autolinks <https://...>
        text = re.sub(
            r"<(https?://[^>\s]+)>",
            lambda m: store(
                f'<a href="{html.escape(m.group(1), quote=True)}" target="_blank" rel="noopener">'
                f"{html.escape(m.group(1), quote=False)}</a>"
            ),
            text,
        )

        # Escape remaining HTML characters so literal <mapname>, <p>, etc. show safely.
        text = html.escape(text, quote=False)

        # Bold, italic, strikethrough.
        text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
        text = re.sub(r"~~(.+?)~~", r"<del>\1</del>", text)
        text = re.sub(r"(?<!\*)\*(?!\s)(.+?)(?<!\s)\*(?!\*)", r"<em>\1</em>", text)

        for _ in range(3):
            if "@@MDINL" not in text:
                break
            for tok, frag in placeholders.items():
                if tok in text:
                    text = text.replace(tok, frag)
        return text

    def render(self, md: str) -> str:
        lines = md.replace("\r\n", "\n").replace("\r", "\n").split("\n")
        n = len(lines)
        i = 0
        out: List[str] = []

        while i < n:
            line = lines[i]
            stripped = line.strip()

            if not stripped:
                i += 1
                continue

            # Fenced code block
            if stripped.startswith("```"):
                code_lines: List[str] = []
                i += 1
                while i < n and not lines[i].strip().startswith("```"):
                    code_lines.append(lines[i])
                    i += 1
                if i < n:
                    i += 1  # consume closing fence
                escaped = html.escape("\n".join(code_lines), quote=False)
                out.append(
                    '<div class="code-block">'
                    '<button type="button" class="copy-btn" data-copy-code aria-label="Copy code">Copy</button>'
                    f"<pre><code>{escaped}</code></pre>"
                    "</div>"
                )
                continue

            # Horizontal rule
            if re.match(r"^(?:-{3,}|\*{3,}|_{3,})$", stripped):
                out.append('<hr class="guide-hr">')
                i += 1
                continue

            # Subheadings (## -> h3, ### -> h4, #### -> h5)
            hm = re.match(r"^(#{2,4})\s+(.+)$", stripped)
            if hm:
                hashes = len(hm.group(1))
                sub_level = hashes - 1  # ## => 1, ### => 2, #### => 3
                html_level = min(hashes + 1, 6)
                raw_title = hm.group(2).strip()
                plain = strip_markdown_to_plain(raw_title)
                sub_id = self._unique_sub_id(plain)
                self._heading_texts.append((sub_id, plain, []))
                inner = self.render_inline(raw_title)
                out.append(
                    f'<h{html_level} id="{sub_id}" class="sub-heading sub-heading--{sub_level}">'
                    f"{inner}"
                    f'<a class="anchor-link" href="#{sub_id}" aria-label="Link to {html.escape(plain)}">#</a>'
                    f"</h{html_level}>"
                )
                i += 1
                continue

            # Pipe table
            if "|" in line and i + 1 < n and is_table_sep(lines[i + 1]):
                header_cells = split_table_row(line)
                i += 2
                body_rows: List[List[str]] = []
                while i < n and lines[i].strip() and "|" in lines[i]:
                    body_rows.append(split_table_row(lines[i]))
                    i += 1
                thead = (
                    "<thead><tr>"
                    + "".join(f"<th>{self.render_inline(c, allow_br=True)}</th>" for c in header_cells)
                    + "</tr></thead>"
                )
                first_col_header = strip_markdown_to_plain(header_cells[0]).lower() if header_cells else ""
                tbody_rows_html = []
                for row in body_rows:
                    first_plain = strip_markdown_to_plain(row[0]) if row else ""
                    is_bare_number = bool(re.fullmatch(r"-?\d+", first_plain))
                    is_anchorable = bool(first_plain) and not (
                        is_bare_number and first_col_header in ("value", "digit", "index / hex")
                    )
                    row_plain_parts = [strip_markdown_to_plain(c) for c in row]
                    self._append_heading_text(" ".join(p for p in row_plain_parts if p))

                    if is_anchorable:
                        row_id = self._unique_sub_id(first_plain)
                        rest_plain = " — ".join(p for p in row_plain_parts[1:] if p and p != "-")
                        self.entries.append(
                            IndexEntry(
                                id=row_id,
                                title=first_plain,
                                text=rest_plain,
                                kind="entry",
                            )
                        )
                        cells_html = []
                        for idx, c in enumerate(row):
                            rendered_cell = self.render_inline(c, allow_br=True)
                            if idx == 0:
                                rendered_cell += (
                                    f'<a class="anchor-link row-anchor-link" href="#{row_id}" '
                                    f'aria-label="Link to {html.escape(first_plain)}">#</a>'
                                )
                            cells_html.append(f"<td>{rendered_cell}</td>")
                        tbody_rows_html.append(f'<tr id="{row_id}" class="anchor-row">{"".join(cells_html)}</tr>')
                    else:
                        tbody_rows_html.append(
                            "<tr>"
                            + "".join(f"<td>{self.render_inline(c, allow_br=True)}</td>" for c in row)
                            + "</tr>"
                        )
                tbody = f"<tbody>{''.join(tbody_rows_html)}</tbody>" if tbody_rows_html else ""
                out.append(f'<div class="table-wrap"><table class="guide-table">{thead}{tbody}</table></div>')
                continue

            # Blockquote
            if stripped.startswith(">"):
                q_lines: List[str] = []
                while i < n and lines[i].strip().startswith(">"):
                    q_lines.append(re.sub(r"^\s*>\s?", "", lines[i]))
                    i += 1
                paras = [p.strip() for p in re.split(r"\n{2,}", "\n".join(q_lines)) if p.strip()]
                self._append_heading_text(" ".join(strip_markdown_to_plain(p) for p in paras))
                q_html = "".join(
                    f"<p>{self.render_inline(p).replace(chr(10), '<br>')}</p>" for p in paras
                )
                out.append(f'<blockquote class="guide-quote">{q_html}</blockquote>')
                continue

            # Unordered list
            if re.match(r"^[-*]\s+", stripped):
                items: List[str] = []
                plain_items: List[str] = []
                while i < n and re.match(r"^\s*[-*]\s+", lines[i]):
                    item_txt = re.sub(r"^\s*[-*]\s+", "", lines[i]).strip()
                    i += 1
                    while i < n and lines[i].startswith("  ") and not re.match(r"^\s*[-*]\s+", lines[i]):
                        item_txt += " " + lines[i].strip()
                        i += 1
                    plain_items.append(strip_markdown_to_plain(item_txt))
                    items.append(f"<li>{self.render_inline(item_txt)}</li>")
                self._append_heading_text(" ".join(plain_items))
                out.append(f'<ul class="guide-list">{"".join(items)}</ul>')
                continue

            # Ordered list
            if re.match(r"^\d+\.\s+", stripped):
                items = []
                plain_items = []
                while i < n and re.match(r"^\s*\d+\.\s+", lines[i]):
                    item_txt = re.sub(r"^\s*\d+\.\s+", "", lines[i]).strip()
                    i += 1
                    while i < n and lines[i].startswith("  ") and not re.match(r"^\s*\d+\.\s+", lines[i]):
                        item_txt += " " + lines[i].strip()
                        i += 1
                    plain_items.append(strip_markdown_to_plain(item_txt))
                    items.append(f"<li>{self.render_inline(item_txt)}</li>")
                self._append_heading_text(" ".join(plain_items))
                out.append(f'<ol class="guide-list">{"".join(items)}</ol>')
                continue

            # Standalone image line -> figure
            img_m = re.match(r"^!\[([^\]]*)\]\(([^)\s]+)\)$", stripped)
            if img_m:
                out.append(self.render_figure(img_m.group(2), img_m.group(1)))
                i += 1
                continue

            # Standalone link line -> Workshop-style link card
            link_m = re.match(r"^\[([^\]]+)\]\(([^)\s]+)\)$", stripped)
            if link_m and (i + 1 >= n or not lines[i + 1].strip()):
                label = link_m.group(1).strip()
                href = link_m.group(2).strip()
                if href in GUIDE_BY_FILE:
                    target = GUIDE_BY_FILE[href]
                    out.append(
                        f'<a class="link-card link-card--internal" href="{href}">'
                        '<span class="link-card-eyebrow">TTT Classic Guide</span>'
                        f'<span class="link-card-title">{html.escape(target.title)}</span>'
                        f'<span class="link-card-desc">{html.escape(target.description)}</span>'
                        "</a>"
                    )
                else:
                    safe_href = html.escape(href, quote=True)
                    eyebrow = "Steam Workshop" if "workshop" in href else "External Link"
                    out.append(
                        f'<a class="link-card link-card--external" href="{safe_href}" target="_blank" rel="noopener">'
                        f'<span class="link-card-eyebrow">{eyebrow}</span>'
                        f'<span class="link-card-title">{html.escape(label)}</span>'
                        f'<span class="link-card-url">{html.escape(href)}</span>'
                        "</a>"
                    )
                i += 1
                continue

            # Paragraph (collect consecutive plain lines)
            p_lines: List[str] = []
            while i < n:
                cur = lines[i]
                cs = cur.strip()
                if (
                    not cs
                    or cs.startswith("```")
                    or cs.startswith(">")
                    or re.match(r"^#{2,4}\s+", cs)
                    or re.match(r"^(?:-{3,}|\*{3,}|_{3,})$", cs)
                    or re.match(r"^[-*]\s+", cs)
                    or re.match(r"^\d+\.\s+", cs)
                    or re.match(r"^!\[([^\]]*)\]\(([^)\s]+)\)$", cs)
                    or ("|" in cur and i + 1 < n and is_table_sep(lines[i + 1]))
                ):
                    break
                p_lines.append(cur)
                i += 1
            self._append_heading_text(strip_markdown_to_plain(" ".join(p_lines)))
            rendered_p = "<br>\n".join(self.render_inline(ln) for ln in p_lines)
            out.append(f"<p>{rendered_p}</p>")

        for sub_id, sub_title, parts in self._heading_texts:
            self.entries.append(
                IndexEntry(
                    id=sub_id,
                    title=sub_title,
                    text=" ".join(parts).strip()[:1200],
                    kind="heading",
                )
            )

        return "\n".join(out)


@dataclass
class Section:
    id: str
    title: str
    filename: str
    html_body: str
    plain_text: str
    entries: List[IndexEntry]


def load_guide_sections(guide: GuideMeta, source_dir: Path, output_dir: Path) -> List[Section]:
    folder = source_dir / guide.slug
    files = ordered_section_files(folder)
    sections: List[Section] = []
    used_ids: Dict[str, int] = {}

    for path in files:
        raw = path.read_text(encoding="utf-8")
        lines = raw.replace("\r\n", "\n").replace("\r", "\n").split("\n")
        first = lines[0].strip() if lines else path.stem
        title = re.sub(r"^#\s+", "", first).strip()
        body = "\n".join(lines[1:]).strip()

        base_id = slugify(title)
        count = used_ids.get(base_id, 0) + 1
        used_ids[base_id] = count
        sec_id = base_id if count == 1 else f"{base_id}-{count}"

        renderer = MarkdownRenderer(sec_id, output_dir)
        body_html = renderer.render(body)
        sections.append(
            Section(
                id=sec_id,
                title=title,
                filename=path.name,
                html_body=body_html,
                plain_text=strip_markdown_to_plain(body),
                entries=renderer.entries,
            )
        )
    return sections


def load_single_doc_sections(path: Path, output_dir: Path) -> Tuple[str, List[Section]]:
    raw = path.read_text(encoding="utf-8")
    lines = raw.replace("\r\n", "\n").replace("\r", "\n").split("\n")

    # Strip optional YAML front matter.
    if lines and lines[0].strip() == "---":
        end_fm = next((idx for idx in range(1, len(lines)) if lines[idx].strip() == "---"), None)
        if end_fm is not None:
            lines = lines[end_fm + 1 :]

    # Drop leading blank lines and top-level # Title.
    while lines and not lines[0].strip():
        lines.pop(0)
    if lines and re.match(r"^#\s+", lines[0].strip()):
        lines.pop(0)

    intro_lines: List[str] = []
    raw_sections: List[Tuple[str, List[str]]] = []
    cur_title: Optional[str] = None
    cur_lines: List[str] = []

    for line in lines:
        hm = re.match(r"^##\s+(.+)$", line.strip())
        if hm:
            if cur_title is not None:
                raw_sections.append((cur_title, cur_lines))
            cur_title = hm.group(1).strip()
            cur_lines = []
        elif cur_title is None:
            intro_lines.append(line)
        else:
            cur_lines.append(line)

    if cur_title is not None:
        raw_sections.append((cur_title, cur_lines))

    intro_md = "\n".join(intro_lines).strip()
    intro_html = MarkdownRenderer("intro", output_dir).render(intro_md) if intro_md else ""

    sections: List[Section] = []
    used_ids: Dict[str, int] = {}
    for title, sec_lines in raw_sections:
        body = "\n".join(sec_lines).strip()
        base_id = slugify(title)
        count = used_ids.get(base_id, 0) + 1
        used_ids[base_id] = count
        sec_id = base_id if count == 1 else f"{base_id}-{count}"

        renderer = MarkdownRenderer(sec_id, output_dir)
        body_html = renderer.render(body)
        sections.append(
            Section(
                id=sec_id,
                title=title,
                filename=path.name,
                html_body=body_html,
                plain_text=strip_markdown_to_plain(body),
                entries=renderer.entries,
            )
        )
    return intro_html, sections


def render_head(
    output_dir: Path,
    title: str,
    description: str,
    url_path: str = "",
    og_title: Optional[str] = None,
    image_path: str = "assets/logo.png",
    large_image: bool = False,
) -> str:
    safe_title = html.escape(title)
    safe_og_title = html.escape(og_title or title)
    safe_desc = html.escape(description)
    canonical = f"{SITE_URL}/{url_path}" if url_path else f"{SITE_URL}/"
    image_url = f"{SITE_URL}/{image_path}"
    card_type = "summary_large_image" if large_image else "summary"
    style_href = cache_bust(output_dir, "assets/style.css")
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{safe_title}</title>
  <meta name="description" content="{safe_desc}">
  <meta name="theme-color" content="#ffc900">
  <meta property="og:site_name" content="TTT Classic">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{safe_og_title}">
  <meta property="og:description" content="{safe_desc}">
  <meta property="og:url" content="{html.escape(canonical)}">
  <meta property="og:image" content="{html.escape(image_url)}">
  <meta name="twitter:card" content="{card_type}">
  <link rel="icon" href="assets/icon_ttt.png">
  <link rel="stylesheet" href="{style_href}">
</head>"""


def render_header(active_nav: str, with_sidebar_toggle: bool = False, brand_sub: str = "") -> str:
    toggle = (
        '<button type="button" class="vgui-button sidebar-toggle" id="sidebarToggle" '
        'aria-label="Show sections" aria-expanded="false">Sections</button>'
        if with_sidebar_toggle
        else ""
    )
    sub = f'<span class="brand-sub">{html.escape(brand_sub)}</span>' if brand_sub else ""
    home_cls = ' class="is-active"' if active_nav == "home" else ""
    guides_cls = ' class="is-active"' if active_nav == "guides" else ""
    return f"""  <header class="site-header">
    <div class="header-inner">
      {toggle}
      <a class="brand" href="index.html">
        <img class="brand-logo" src="assets/logo.png" alt="" width="22" height="22">
        <span class="brand-name">TTT Classic</span>
        {sub}
      </a>
      <nav class="header-links" aria-label="Site navigation">
        <a href="index.html"{home_cls}>Home</a>
        <a href="guides.html"{guides_cls}>Guides</a>
        <a href="{STEAM_WORKSHOP_URL}" target="_blank" rel="noopener">Workshop</a>
        <a href="{DISCORD_URL}" target="_blank" rel="noopener">Discord</a>
        <a href="{STEAM_STORE_URL}" target="_blank" rel="noopener">Steam</a>
      </nav>
    </div>
  </header>"""


def render_footer() -> str:
    return f"""  <footer class="site-footer">
    <span>TTT Classic by Crazydog</span>
    <a href="index.html">Home</a>
    <a href="guides.html">Guides</a>
    <a href="privacy.html">Privacy</a>
    <a href="{STEAM_STORE_URL}" target="_blank" rel="noopener">Steam</a>
    <a href="{STEAM_WORKSHOP_URL}" target="_blank" rel="noopener">Workshop</a>
    <a href="{DISCORD_URL}" target="_blank" rel="noopener">Discord</a>
  </footer>"""


def render_tabs(items: List[GuideMeta], active_slug: str) -> str:
    tabs = []
    for g in items:
        if g.slug == active_slug:
            tabs.append(
                f'<a class="sheet-tab is-active" href="{g.slug}.html" aria-current="page">'
                f"{html.escape(g.short_title)}</a>"
            )
        else:
            tabs.append(f'<a class="sheet-tab" href="{g.slug}.html">{html.escape(g.short_title)}</a>')
    return "\n          ".join(tabs)


def render_guide_tabs(active_slug: str) -> str:
    return render_tabs(GUIDES, active_slug)


def render_guide_page(output_dir: Path, guide: GuideMeta, sections: List[Section]) -> str:
    toc_items: List[str] = []
    article_sections: List[str] = []

    for sec in sections:
        toc_items.append(
            f'<li class="toc-item" data-toc-text="{html.escape(sec.title.lower())}">'
            f'<a class="toc-link" href="#{sec.id}" data-section-id="{sec.id}">'
            f'<span class="toc-label">{html.escape(sec.title)}</span>'
            "</a>"
            "</li>"
        )
        article_sections.append(
            f'<section class="guide-section" id="{sec.id}" data-section-title="{html.escape(sec.title)}">\n'
            f'  <h2 class="section-title">{html.escape(sec.title)}'
            f'<a class="anchor-link" href="#{sec.id}" aria-label="Link to {html.escape(sec.title)}">#</a></h2>\n'
            f'  <div class="section-body">\n{sec.html_body}\n  </div>\n'
            f"</section>"
        )

    site_js = cache_bust(output_dir, "assets/site.js")
    return f"""{render_head(output_dir, f"{guide.title} - TTT Classic", guide.description, url_path=f"{guide.slug}.html", og_title=guide.title)}
<body class="page-guide" data-guide="{guide.slug}">
{render_header(active_nav="guides", with_sidebar_toggle=True, brand_sub="Guides")}

  <div class="guide-layout">
    <aside class="sidebar vgui-frame" id="sidebar" aria-label="Sections of this guide">
      <div class="frame-title">{ICON_IMG}<span>Sections</span></div>
      <div class="sidebar-filter">
        <input type="search" id="tocFilter" class="vgui-input" placeholder="Filter sections" aria-label="Filter sections">
      </div>
      <ol class="toc-list" id="tocList">
        {"".join(toc_items)}
      </ol>
    </aside>
    <div class="sidebar-backdrop" id="sidebarBackdrop"></div>

    <main class="guide-main vgui-frame">
      <div class="frame-title">{ICON_IMG}<h1>{html.escape(guide.title)}</h1></div>
      <nav class="sheet-tabs" aria-label="Guides">
          {render_guide_tabs(guide.slug)}
      </nav>
      <div class="sheet-page">
        <div class="guide-intro">
          <p class="guide-lead">{html.escape(guide.description)}</p>
          <div class="guide-toolbar">
            <input type="search" id="pageSearch" class="vgui-input page-search-input" placeholder="Search this guide (press /)" aria-label="Search this guide">
            <span class="page-search-status" id="pageSearchStatus" aria-live="polite"></span>
          </div>
        </div>

        <article class="guide-content" id="guideContent">
        {"".join(article_sections)}
        </article>
      </div>
    </main>
  </div>

{render_footer()}

  <button type="button" class="vgui-button back-to-top" id="backToTop" aria-label="Back to top">Top</button>
  <div class="lightbox" id="lightbox" hidden><img alt=""></div>
  <script src="{site_js}"></script>
</body>
</html>
"""


def render_privacy_doc_page(
    output_dir: Path, doc: GuideMeta, intro_html: str, sections: List[Section]
) -> str:
    toc_items: List[str] = []
    article_sections: List[str] = []

    for sec in sections:
        toc_items.append(
            f'<li class="toc-item" data-toc-text="{html.escape(sec.title.lower())}">'
            f'<a class="toc-link" href="#{sec.id}" data-section-id="{sec.id}">'
            f'<span class="toc-label">{html.escape(sec.title)}</span>'
            "</a>"
            "</li>"
        )
        article_sections.append(
            f'<section class="guide-section" id="{sec.id}" data-section-title="{html.escape(sec.title)}">\n'
            f'  <h2 class="section-title">{html.escape(sec.title)}'
            f'<a class="anchor-link" href="#{sec.id}" aria-label="Link to {html.escape(sec.title)}">#</a></h2>\n'
            f'  <div class="section-body">\n{sec.html_body}\n  </div>\n'
            f"</section>"
        )

    intro_block = f'<div class="guide-intro doc-intro">\n{intro_html}\n        </div>\n' if intro_html else ""
    site_js = cache_bust(output_dir, "assets/site.js")
    return f"""{render_head(output_dir, f"{doc.title} - TTT Classic", doc.description, url_path=f"{doc.slug}.html", og_title=doc.title)}
<body class="page-guide page-doc" data-guide="{doc.slug}">
{render_header(active_nav="privacy", with_sidebar_toggle=True, brand_sub="Privacy")}

  <div class="guide-layout">
    <aside class="sidebar vgui-frame" id="sidebar" aria-label="Sections of this page">
      <div class="frame-title">{ICON_IMG}<span>Sections</span></div>
      <ol class="toc-list" id="tocList">
        {"".join(toc_items)}
      </ol>
    </aside>
    <div class="sidebar-backdrop" id="sidebarBackdrop"></div>

    <main class="guide-main vgui-frame">
      <div class="frame-title">{ICON_IMG}<h1>{html.escape(doc.title)}</h1></div>
      <nav class="sheet-tabs" aria-label="Privacy documents">
          {render_tabs(PRIVACY_DOCS, doc.slug)}
      </nav>
      <div class="sheet-page">
        {intro_block}
        <article class="guide-content" id="guideContent">
        {"".join(article_sections)}
        </article>
      </div>
    </main>
  </div>

{render_footer()}

  <button type="button" class="vgui-button back-to-top" id="backToTop" aria-label="Back to top">Top</button>
  <script src="{site_js}"></script>
</body>
</html>
"""


def render_guides_hub_page(output_dir: Path) -> str:
    items: List[str] = []
    for g in GUIDES:
        items.append(
            f'<li><a class="menu-item" href="{g.slug}.html">'
            f'<span class="menu-item-name">{html.escape(g.short_title)}</span>'
            f'<span class="menu-item-desc">{html.escape(g.description)}</span>'
            "</a></li>"
        )

    site_js = cache_bust(output_dir, "assets/site.js")
    search_js = cache_bust(output_dir, "assets/search-index.js")
    return f"""{render_head(output_dir, "Guides - TTT Classic", "Documentation for TTT Classic: settings and commands, mapping, the entity menu, the Workshop, and custom player models.", url_path="guides.html", og_title="TTT Classic Guides")}
<body class="page-index">
{render_header(active_nav="guides", brand_sub="Guides")}

  <main class="menu-layout">
    <div class="menu-col">
      <h1 class="menu-title">Guides</h1>
      <p class="menu-subtitle">Documentation for players, server hosts and mappers.</p>
      <ul class="menu-list">
        {"".join(items)}
      </ul>
    </div>

    <aside class="menu-side">
      <section class="news-box">
        <h2><span class="hl">Search</span> all guides</h2>
        <div class="global-search-wrap">
          <input type="search" id="globalSearch" class="vgui-input" placeholder="A cvar, entity or command" aria-label="Search all guides">
          <div class="global-search-results" id="globalSearchResults" hidden></div>
        </div>
        <p class="news-note">Press / to search from anywhere on this page.</p>
      </section>
      <section class="news-box">
        <h2><span class="hl">Links</span></h2>
        <ul class="news-links">
          <li><a href="index.html">TTT Classic Home</a></li>
          <li><a href="{STEAM_STORE_URL}" target="_blank" rel="noopener">TTT Classic on Steam</a></li>
          <li><a href="{STEAM_WORKSHOP_URL}" target="_blank" rel="noopener">Steam Workshop</a></li>
          <li><a href="{DISCORD_URL}" target="_blank" rel="noopener">Discord Server</a></li>
        </ul>
      </section>
    </aside>
  </main>

{render_footer()}

  <div class="lightbox" id="lightbox" hidden><img alt=""></div>
  <script src="{search_js}"></script>
  <script src="{site_js}"></script>
</body>
</html>
"""


STEAM_ICON_SVG = (
    '<svg class="cta-icon" viewBox="0 0 24 24" width="20" height="20" aria-hidden="true" fill="currentColor">'
    '<path d="M11.98 0C5.66 0 .48 4.9.04 11.1l6.43 2.66a3.4 3.4 0 0 1 1.92-.59l2.86-4.14v-.06a4.54 4.54 0 1 1 4.54 4.54h-.11l-4.08 2.91c0 .05.01.1.01.15a3.41 3.41 0 0 1-6.75.67L.27 15.35A12 12 0 1 0 11.98 0zM7.53 18.18l-1.47-.61a2.56 2.56 0 0 0 4.8-1.1 2.57 2.57 0 0 0-3.51-2.38l1.52.63a1.88 1.88 0 1 1-1.34 3.46zm11.29-9.21a3.03 3.03 0 1 0-6.06 0 3.03 3.03 0 0 0 6.06 0zm-5.3.01a2.28 2.28 0 1 1 4.55 0 2.28 2.28 0 0 1-4.55 0z"/>'
    "</svg>"
)

DISCORD_ICON_SVG = (
    '<svg class="cta-icon" viewBox="0 0 24 24" width="20" height="20" aria-hidden="true" fill="currentColor">'
    '<path d="M20.32 4.37a19.8 19.8 0 0 0-4.89-1.52.07.07 0 0 0-.08.04c-.21.38-.44.87-.61 1.26a18.27 18.27 0 0 0-5.49 0 12.64 12.64 0 0 0-.62-1.26.08.08 0 0 0-.08-.04A19.74 19.74 0 0 0 3.67 4.37a.07.07 0 0 0-.03.03C.53 9.05-.32 13.58.1 18.06a.08.08 0 0 0 .03.06 19.9 19.9 0 0 0 5.99 3.03.08.08 0 0 0 .08-.03c.46-.63.87-1.3 1.22-2a.08.08 0 0 0-.04-.1 13.1 13.1 0 0 1-1.87-.9.08.08 0 0 1-.01-.12c.13-.1.25-.2.37-.29a.07.07 0 0 1 .08-.01c3.93 1.79 8.18 1.79 12.06 0a.07.07 0 0 1 .08.01c.12.1.25.2.37.29a.08.08 0 0 1-.01.13c-.6.35-1.22.65-1.87.89a.08.08 0 0 0-.04.11c.36.7.77 1.36 1.22 2a.08.08 0 0 0 .08.03 19.84 19.84 0 0 0 6-3.03.08.08 0 0 0 .03-.06c.5-5.18-.84-9.68-3.55-13.66a.06.06 0 0 0-.03-.03zM8.02 15.33c-1.18 0-2.16-1.08-2.16-2.42 0-1.33.96-2.42 2.16-2.42 1.21 0 2.18 1.1 2.16 2.42 0 1.33-.96 2.42-2.16 2.42zm7.97 0c-1.18 0-2.16-1.08-2.16-2.42 0-1.33.96-2.42 2.16-2.42 1.21 0 2.18 1.1 2.16 2.42 0 1.33-.95 2.42-2.16 2.42z"/>'
    "</svg>"
)


def render_home_page(output_dir: Path) -> str:
    screenshots = [
        ("images/site/boat.jpg", "A round in progress on a boat, watched in spectator Free Look."),
        ("images/site/traitor_room.jpg", "A traitor's view of a bedroom full of bodies."),
        ("images/site/detective.jpg", "A detective's visualizer replaying a rooftop sniper kill."),
        ("images/site/round_report.jpg", "The round report after the traitors win."),
    ]
    shot_cards: List[str] = []
    for src, cap in screenshots:
        size = image_size(output_dir / src)
        dims = f' width="{size[0]}" height="{size[1]}"' if size else ""
        busted = cache_bust(output_dir, src)
        shot_cards.append(
            f'<figure class="shot-card">'
            f'<a class="figure-zoom" href="{busted}" aria-label="Show full size">'
            f'<img src="{busted}" alt="{html.escape(cap)}"{dims} loading="lazy"></a>'
            "</figure>"
        )

    guide_rows: List[str] = []
    for g in GUIDES:
        guide_rows.append(
            f'<tr>'
            f'<td><a href="{g.slug}.html">{html.escape(g.short_title)}</a></td>'
            f'<td>{html.escape(g.description)}</td>'
            f"</tr>"
        )

    site_js = cache_bust(output_dir, "assets/site.js")
    search_js = cache_bust(output_dir, "assets/search-index.js")
    return f"""{render_head(output_dir, "TTT Classic - Trouble in Terrorist Town for Half-Life", "A faithful demake of Trouble in Terrorist Town rebuilt for Half-Life's GoldSrc engine. Free on Steam with Workshop support, proximity voice, and full mapping tools.", url_path="", image_path="images/site/boat.jpg", large_image=True)}
<body class="page-home">
{render_header(active_nav="home")}

  <div class="home-wrap">
    <section class="menu-layout" aria-label="Main menu">
      <div class="menu-col">
        <h1 class="menu-title">TTT Classic</h1>
        <p class="menu-subtitle">Trouble in Terrorist Town, rebuilt from the ground up for Half-Life's GoldSrc engine.</p>

        <div class="home-cta-row">
          <a class="vgui-button vgui-button--cta vgui-button--steam" href="{STEAM_STORE_URL}" target="_blank" rel="noopener">
            {STEAM_ICON_SVG}
            <span>Play Free on Steam</span>
          </a>
          <a class="vgui-button vgui-button--cta vgui-button--discord" href="{DISCORD_URL}" target="_blank" rel="noopener">
            {DISCORD_ICON_SVG}
            <span>Join the Discord</span>
          </a>
        </div>

        <ul class="menu-list">
          <li>
            <a class="menu-item" href="guides.html">
              <span class="menu-item-name">Guides &amp; Docs</span>
              <span class="menu-item-desc">Settings, CVars, mapping entities, Entity Menu, Workshop, and player skins.</span>
            </a>
          </li>
          <li>
            <a class="menu-item" href="{STEAM_WORKSHOP_URL}" target="_blank" rel="noopener">
              <span class="menu-item-name">Steam Workshop</span>
              <span class="menu-item-desc">Browse and subscribe to custom maps, player skins, and addons in-game.</span>
            </a>
          </li>
        </ul>
      </div>

      <aside class="menu-side">
        <section class="news-box">
          <h2><span class="hl">Search</span> the guides</h2>
          <div class="global-search-wrap">
            <input type="search" id="globalSearch" class="vgui-input" placeholder="A cvar, entity or command" aria-label="Search all guides">
            <div class="global-search-results" id="globalSearchResults" hidden></div>
          </div>
          <p class="news-note">Press / to search from anywhere on this page.</p>
        </section>
      </aside>
    </section>

    <main class="home-panels">
      <section class="vgui-frame">
        <div class="frame-title">{ICON_IMG}<h2>About the Game</h2></div>
        <div class="home-panel-body">
          <p>TTT Classic re-imagines Garry's Mod's <strong>Trouble in Terrorist Town</strong> within the look, movement, and constraints of an early-2000s Half-Life mod &mdash; paired with modern quality-of-life features and full Steamworks integration.</p>
          <div class="roles-grid">
            <div class="role-box role-box--innocent">
              <h3>Innocents</h3>
              <p>The majority of the server. Watch who disappears, share what you see, and survive until the Traitors are caught or the round timer runs out.</p>
            </div>
            <div class="role-box role-box--traitor">
              <h3>Traitors</h3>
              <p>A small, hidden team who know each other's identities. Spend equipment credits on traps, C4, decoys, and silenced weapons to eliminate everyone else.</p>
            </div>
            <div class="role-box role-box--detective">
              <h3>Detectives</h3>
              <p>Publicly proven Innocents equipped with forensic tools like the DNA Scanner, Health Station, and Binoculars to investigate corpses and lead the search.</p>
            </div>
          </div>
          <ul class="feature-list">
            <li>Positional proximity voice chat alongside radio and team channels</li>
            <li>World pings, scannable DNA, corpse search, and traitor silhouettes</li>
            <li>In-game Steam Workshop browser, uploader, and server addon syncing</li>
            <li>In-game Entity Menu for placing and editing map entities without recompiling</li>
            <li>Custom player skins, color tints, and built-in model importer</li>
            <li>Dedicated and listen server support with bots, map voting, and karma</li>
          </ul>
        </div>
      </section>

      <section class="vgui-frame">
        <div class="frame-title">{ICON_IMG}<h2>Screenshots</h2></div>
        <div class="home-panel-body">
          <div class="shot-grid">
            {"".join(shot_cards)}
          </div>
        </div>
      </section>

      <section class="vgui-frame">
        <div class="frame-title">{ICON_IMG}<h2>Documentation</h2></div>
        <div class="home-panel-body">
          <div class="table-wrap guide-index-table">
            <table class="guide-table">
              <thead>
                <tr><th>Guide</th><th>Topics</th></tr>
              </thead>
              <tbody>
                {"".join(guide_rows)}
              </tbody>
            </table>
          </div>
        </div>
      </section>
    </main>
  </div>

{render_footer()}

  <div class="lightbox" id="lightbox" hidden><img alt=""></div>
  <script src="{search_js}"></script>
  <script src="{site_js}"></script>
</body>
</html>
"""


def build_site(source_dir: Path, output_dir: Path) -> None:
    root_dir = Path(__file__).resolve().parent
    output_dir.mkdir(parents=True, exist_ok=True)
    if output_dir.resolve() != root_dir:
        for static_dir in ("assets", "images"):
            src_dir = root_dir / static_dir
            if src_dir.is_dir():
                shutil.copytree(src_dir, output_dir / static_dir, dirs_exist_ok=True)
        for static_file in ("CNAME", ".nojekyll"):
            src_file = root_dir / static_file
            if src_file.is_file():
                shutil.copy2(src_file, output_dir / static_file)

    assets_dir = output_dir / "assets"
    assets_dir.mkdir(parents=True, exist_ok=True)

    search_index: List[Dict[str, str]] = []
    guide_counts: Dict[str, int] = {}

    for guide in GUIDES:
        sections = load_guide_sections(guide, source_dir, output_dir)
        guide_counts[guide.slug] = len(sections)
        (output_dir / f"{guide.slug}.html").write_text(
            render_guide_page(output_dir, guide, sections), encoding="utf-8"
        )
        for sec in sections:
            search_index.append(
                {
                    "guide": guide.slug,
                    "guideTitle": guide.short_title,
                    "id": sec.id,
                    "title": sec.title,
                    "kind": "section",
                    "text": sec.plain_text[:4000],
                }
            )
            for entry in sec.entries:
                search_index.append(
                    {
                        "guide": guide.slug,
                        "guideTitle": guide.short_title,
                        "sectionTitle": sec.title,
                        "id": entry.id,
                        "title": entry.title,
                        "kind": entry.kind,
                        "text": entry.text[:1000],
                    }
                )

    index_json = json.dumps(search_index, ensure_ascii=False, separators=(",", ":"))
    (assets_dir / "search-index.json").write_text(index_json + "\n", encoding="utf-8")
    (assets_dir / "search-index.js").write_text(
        "window.TTT_SEARCH_INDEX = " + index_json + ";\n",
        encoding="utf-8",
    )
    (output_dir / "guides.html").write_text(
        render_guides_hub_page(output_dir), encoding="utf-8"
    )
    (output_dir / "index.html").write_text(
        render_home_page(output_dir), encoding="utf-8"
    )

    doc_counts: Dict[str, int] = {}
    for doc in PRIVACY_DOCS:
        doc_path = source_dir / f"{doc.slug}.md"
        if doc_path.is_file():
            intro_html, doc_sections = load_single_doc_sections(doc_path, output_dir)
            doc_counts[doc.slug] = len(doc_sections)
            (output_dir / f"{doc.slug}.html").write_text(
                render_privacy_doc_page(output_dir, doc, intro_html, doc_sections),
                encoding="utf-8",
            )

    total = sum(guide_counts.values())
    print(f"Built tttclassic.com ({len(GUIDES)} guides, {total} sections) in {output_dir.resolve()}")
    for g in GUIDES:
        print(f"  - {g.slug}.html ({guide_counts[g.slug]} sections)")
    for d in PRIVACY_DOCS:
        if d.slug in doc_counts:
            print(f"  - {d.slug}.html ({doc_counts[d.slug]} sections)")


def main() -> None:
    root_dir = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description="Build tttclassic.com static site from Markdown guides.")
    parser.add_argument("--source", type=Path, default=root_dir / "content", help="Markdown content directory")
    parser.add_argument("--output", type=Path, default=root_dir / "_site", help="Output website directory")
    args = parser.parse_args()
    build_site(args.source, args.output)


if __name__ == "__main__":
    main()
