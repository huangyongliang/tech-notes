#!/usr/bin/env python3
"""Build the miniapp catalog from the site's merged knowledge topics.

The topic list and chapter order come from the homepage rows and each topic's
chapter table, not from sorted directory names. Inbox and site chrome stay
out. The manifest written to miniprogram/content-selection.json must match.

Writes miniprogram/data/catalog.ts with topic cards and the full search index.
Each topic's block tree goes to miniprogram/packages/<topic>/content.ts.
```mermaid fences are rendered to PNGs in the reader subpackage by
scripts/render_mermaid.py (mmdc). The miniapp shows those images with native
components. No network, no web-view, no runtime Markdown parser.

Usage:
  python3 scripts/build_miniapp_content.py

Test: python3 scripts/test_miniapp_content.py
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import render_mermaid
import site_catalog

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "miniprogram" / "data" / "catalog.ts"
PACKAGES_TS = ROOT / "miniprogram" / "data" / "packages.ts"
SELECTION = ROOT / "miniprogram" / "content-selection.json"
SOURCE_COMMIT = "f69b6c1559a821463f05005cc1ca825763211030"

# Homepage order. Roadmap is a document, not a topic card.
TOPIC_ORDER = (
    "roadmap",
    "getting-started",
    "cs-basics",
    "cs-theory",
    "programming-basics",
    "java",
    "microservices",
    "ai",
    "programming",
    "web",
    "systems",
    "devops",
    "product-research",
    "software-engineering",
    "sre",
)
EXCLUDED_TOPICS = {"inbox"}
GROUP_OF = {
    "getting-started": "基础",
    "cs-basics": "基础",
    "cs-theory": "基础",
    "programming-basics": "基础",
    "java": "技术栈",
    "microservices": "技术栈",
    "ai": "技术栈",
    "programming": "专题",
    "web": "专题",
    "systems": "专题",
    "devops": "专题",
    "product-research": "专题",
    "software-engineering": "专题",
    "sre": "专题",
}
# Card English names already on the v2 topics page.
CARD_TITLE_EN = {
    "getting-started": "Getting Started",
    "cs-basics": "CS Basics",
    "programming-basics": "Programming Basics",
    "java": "Java Stack",
}
CARD_BLURB = {
    "getting-started": "电脑、网络、自学方法",
    "cs-basics": "组成 · OS · Linux · Git · 网络 · DSA",
    "programming-basics": "第一门语言 C · 核心概念 · 小项目",
    "java": "语言 · JVM · 并发 · Spring",
}
EDITORIAL_STATUS = {
    "complete": ("complete", "已完成"),
    "building": ("wip", "搭建中"),
    "planned": ("todo", "待开始"),
}
CHAPTER_ROW_RE = re.compile(
    r"^\|\s*(?P<num>\d+)\s*\|\s*\[[^\]]+\]\((?P<href>[^)/]+)/?\)\s*\|.*\|\s*[🟢🟡⚪]\s*\|\s*$",
    re.M,
)

ROADMAP_PATH = "topics/roadmap/README.md"
STATUS_LABEL = {"wip": "搭建中", "todo": "待开始", "complete": "已完成"}
HAN_RE = re.compile(r"[\u4e00-\u9fff]")
FENCE_RE = re.compile(r"```[\s\S]*?```")
DETAILS_RE = re.compile(r"<details[\s\S]*?</details>", re.I)
LINK_RE = re.compile(r"\[([^\]]*)\]\([^)]*\)")
URL_RE = re.compile(r"https?://\S+")
H1_RE = re.compile(r"^#\s+(.*)$")
HEADING_RE = re.compile(r"^(#{2,6})\s+(.*?)\s*#*\s*$")
LIST_RE = re.compile(r"^(\s*)([-*]|\d+\.)\s+(.*)$")
TABLE_SEP_RE = re.compile(r"^\s*\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)+\|?\s*$")
ALERT_RE = re.compile(r"^\[!(NOTE|TIP|WARNING)\]\s*$", re.I)
SUMMARY_RE = re.compile(r"<summary>(.*?)</summary>", re.I | re.S)
LATIN_TOKEN_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9/&+.'’:-]*|&|/")


def chapter_dirs_on_disk(topic_id: str) -> list[str]:
    root = ROOT / "topics" / topic_id
    names = []
    for child in sorted(root.iterdir()):
        if child.is_dir() and (child / "README.md").is_file():
            names.append(child.name)
    return names


def chapters_in_table(topic_id: str) -> list[tuple[str, str]]:
    """Chapter number and directory, in the topic README table order."""
    text = (ROOT / "topics" / topic_id / "README.md").read_text(encoding="utf-8")
    found: list[tuple[str, str]] = []
    for match in CHAPTER_ROW_RE.finditer(text):
        slug = match.group("href").strip().strip("/")
        if not slug or "/" in slug or slug.startswith("."):
            raise SystemExit(f"{topic_id} chapter link is not a local directory: {slug}")
        found.append((f"{int(match.group('num')):02d}", slug))
    if not found:
        raise SystemExit(f"{topic_id} chapter table is empty")
    slugs = [slug for _num, slug in found]
    if len(slugs) != len(set(slugs)):
        raise SystemExit(f"{topic_id} chapter table repeats a directory")
    disk = chapter_dirs_on_disk(topic_id)
    if sorted(slugs) != disk:
        raise SystemExit(
            f"{topic_id} chapter table drifted from disk.\n"
            f"  table: {slugs}\n"
            f"  disk:  {disk}"
        )
    return found


def blurb_from_homepage(topic_id: str, desc: str) -> str:
    if topic_id in CARD_BLURB:
        return CARD_BLURB[topic_id]
    text = re.sub(r"[，,]\s*\d+\s*个子主题.*$", "", desc.strip())
    text = re.sub(r"\s*·\s*\d+\s*个子主题.*$", "", text)
    text = re.sub(r"[，,]\s*只在网站.*$", "", text)
    text = re.split(r"[;；]", text, maxsplit=1)[0].strip(" ，,·")
    if not text:
        raise SystemExit(f"{topic_id} homepage blurb is empty")
    return text


def title_en_for(topic_id: str, rel: str) -> str:
    if topic_id in CARD_TITLE_EN:
        return CARD_TITLE_EN[topic_id]
    title = site_catalog.PAGE_TITLE_EN.get(rel)
    if not title:
        raise SystemExit(f"no English card title for {rel}")
    return title


def homepage_topics() -> list[dict]:
    """Topic cards in homepage order. Chapter lists follow each site table."""
    text = (ROOT / "website" / "index.md").read_text(encoding="utf-8")
    statuses = site_catalog.homepage_statuses()
    rows: list[dict] = []
    for match in site_catalog.INDEX_ROW_RE.finditer(text):
        href = match.group("href")
        parts = href.split("/")
        if len(parts) != 3 or parts[0] != "topics" or parts[2] != "README.md":
            raise SystemExit(f"unexpected homepage href {href}")
        topic_id = parts[1]
        if topic_id in EXCLUDED_TOPICS:
            raise SystemExit(f"{topic_id} is excluded from the miniapp")
        editorial = statuses.get(href)
        if editorial not in EDITORIAL_STATUS:
            raise SystemExit(f"no editorial status for {href}")
        status, status_label = EDITORIAL_STATUS[editorial]
        if status_label != STATUS_LABEL[status]:
            raise SystemExit(f"status label drifted for {topic_id}")
        row = {
            "id": topic_id,
            "num": f"{int(match.group('num')):02d}",
            "title_zh": match.group("title").strip(),
            "title_en": title_en_for(topic_id, href),
            "blurb": blurb_from_homepage(topic_id, match.group("desc")),
            "status": status,
            "status_label": status_label,
            "group": GROUP_OF.get(topic_id, ""),
            "chapters": [] if topic_id == "roadmap" else chapters_in_table(topic_id),
        }
        if topic_id != "roadmap" and not row["group"]:
            raise SystemExit(f"no group for {topic_id}")
        rows.append(row)
    found_ids = tuple(row["id"] for row in rows)
    if found_ids != TOPIC_ORDER:
        raise SystemExit(f"homepage topic order drifted.\n  site: {found_ids}\n  lock: {TOPIC_ORDER}")
    return rows


def package_ids() -> list[str]:
    """One subpackage per topic, homepage order, including roadmap."""
    return [row["id"] for row in homepage_topics()]


def included_paths(rows: list[dict] | None = None) -> list[str]:
    rows = rows if rows is not None else homepage_topics()
    paths: list[str] = []
    for row in rows:
        paths.append(f"topics/{row['id']}/README.md")
        for _num, slug in row["chapters"]:
            paths.append(f"topics/{row['id']}/{slug}/README.md")
    banned_exact = {"STYLE.md", "CONTRIBUTING.md", "topics/inbox/README.md"}
    for path in paths:
        if path in banned_exact or path.startswith(("topics/inbox/", "notes/", "resources/")):
            raise SystemExit(f"excluded path entered the catalog: {path}")
    if len(paths) != len(set(paths)):
        raise SystemExit("duplicate catalog path")
    return paths


def selection_document(rows: list[dict] | None = None) -> dict:
    rows = rows if rows is not None else homepage_topics()
    paths = included_paths(rows)
    topics = []
    for row in rows:
        source_paths = [f"topics/{row['id']}/README.md"]
        source_paths.extend(
            f"topics/{row['id']}/{slug}/README.md" for _num, slug in row["chapters"]
        )
        topics.append({"id": row["id"], "title": row["title_zh"], "sourcePaths": source_paths})
    return {
        "version": 1,
        "status": "unfrozen",
        "appId": "wx9982c4527dbdc2e3",
        "sourceCommit": SOURCE_COMMIT,
        "repo": "huangyongliang/tech-notes",
        "notes": [
            "收录站点首页上已合并的知识主题，含每个主题首页，以及该主题表格里的章节。",
            "章节顺序跟主题页表格，不按目录名重排。",
            "不收录 inbox，也不收录 STYLE、CONTRIBUTING、notes、resources。",
            "主包只有壳、主题卡和全部搜索索引。每个主题的正文在各自的分包里。",
        ],
        "documentCount": len(paths),
        "included": paths,
        "topics": topics,
        "excluded": [
            "topics/inbox/README.md",
            "notes/",
            "resources/",
            "STYLE.md",
            "CONTRIBUTING.md",
        ],
        "siteBaseUrl": "https://huangyongliang.github.io/tech-notes/",
    }


def count_han(markdown: str) -> int:
    """Chinese characters in body copy.

    Drops fenced code, full <details> answer blocks, and link URLs.
    Link text stays. 400 字/分钟, ceil, minimum 1 minute — see minutes_for().
    """
    text = FENCE_RE.sub("", markdown)
    text = DETAILS_RE.sub("", text)
    text = LINK_RE.sub(r"\1", text)
    text = URL_RE.sub("", text)
    return len(HAN_RE.findall(text))


def minutes_for(han: int) -> int:
    if han <= 0:
        return 1
    return max(1, (han + 399) // 400)


def split_title(title: str) -> tuple[str, str]:
    """Split 「中文名 English」. Trailing Latin tokens are the English name.

    If the Chinese name itself ends in a Latin word (「Linux 与 Shell Linux & Shell」),
    move that word back when the English phrase repeats the opening token.
    """
    parts = title.strip().split()
    en: list[str] = []
    while parts and LATIN_TOKEN_RE.fullmatch(parts[-1]):
        en.append(parts.pop())
    en.reverse()
    if (
        parts
        and len(en) >= 3
        and HAN_RE.search(parts[-1])
        and en[0] != parts[0]
        and parts[0] in en[1:]
    ):
        parts.append(en.pop(0))
    zh = " ".join(parts).strip()
    en_s = " ".join(en).strip()
    if not zh:
        return en_s, ""
    return zh, en_s


def plain(nodes) -> str:
    parts: list[str] = []
    for node in nodes:
        kind = node.get("t")
        if kind in {"text", "code", "link"}:
            parts.append(node.get("v") or "")
        elif kind in {"strong", "em"}:
            parts.append(plain(node.get("c") or []))
    return "".join(parts)


def parse_inlines(src: str) -> list[dict]:
    out: list[dict] = []
    i = 0
    n = len(src)

    def push_text(chunk: str) -> None:
        if not chunk:
            return
        if out and out[-1]["t"] == "text":
            out[-1]["v"] += chunk
        else:
            out.append({"t": "text", "v": chunk})

    while i < n:
        if src.startswith("**", i):
            j = src.find("**", i + 2)
            if j != -1:
                out.append({"t": "strong", "c": parse_inlines(src[i + 2 : j])})
                i = j + 2
                continue
        if src[i] == "`":
            j = src.find("`", i + 1)
            if j != -1:
                out.append({"t": "code", "v": src[i + 1 : j]})
                i = j + 1
                continue
        if src[i] == "[":
            m = re.match(r"\[([^\]]*)\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)", src[i:])
            if m:
                out.append({"t": "link", "v": m.group(1), "href": m.group(2)})
                i += m.end()
                continue
        if src.startswith("![", i):
            m = re.match(r"!\[([^\]]*)\]\([^)]*\)", src[i:])
            if m:
                push_text(m.group(1))
                i += m.end()
                continue
        j = i + 1
        while j < n and src[j] not in "`[*":
            j += 1
        push_text(src[i:j])
        i = j
    return out


def join_lines(lines: list[str]) -> str:
    text = ""
    for raw in lines:
        nxt = raw.strip()
        if not nxt:
            continue
        if not text:
            text = nxt
            continue
        if HAN_RE.match(text[-1]) and HAN_RE.match(nxt[0]):
            text += nxt
        else:
            text += " " + nxt
    return text


def is_block_start(line: str) -> bool:
    s = line.lstrip()
    if not line.strip():
        return False
    if line.startswith(("```", ">", "<details", "<!--", "|", "#")):
        return True
    if line.strip() in {"---", "***"}:
        return True
    if LIST_RE.match(line):
        return True
    return s.startswith("<details")


def parse_details(text: str) -> list[dict]:
    m = SUMMARY_RE.search(text)
    summary = ""
    if m:
        summary = re.sub(r"<[^>]+>", "", m.group(1)).strip()
    body = SUMMARY_RE.sub("", text, count=1)
    body = re.sub(r"</?details[^>]*>", "", body, flags=re.I)
    blocks = parse_blocks(body.strip("\n"))
    if summary == "参考答案":
        return [{"t": "fold", "blocks": blocks}]
    return blocks


def parse_quote(raw_lines: list[str]) -> list[dict]:
    unwrapped: list[str] = []
    for line in raw_lines:
        if line.startswith("> "):
            unwrapped.append(line[2:])
        elif line.startswith(">"):
            unwrapped.append(line[1:])
        else:
            unwrapped.append(line)
    while unwrapped and not unwrapped[0].strip():
        unwrapped.pop(0)
    if unwrapped and ALERT_RE.match(unwrapped[0].strip()):
        kind = unwrapped[0].strip()[2:-1].lower()
        inner = "\n".join(unwrapped[1:]).strip("\n")
        return [{"t": "callout", "kind": kind, "blocks": parse_blocks(inner)}]
    return [{"t": "quote", "blocks": parse_blocks("\n".join(unwrapped).strip("\n"))}]


def split_table_row(row: str) -> list[list[dict]]:
    cells = [c.strip() for c in row.strip().strip("|").split("|")]
    return [parse_inlines(c) for c in cells]


def checkbox_text(rest: str) -> str:
    if rest.startswith("[ ] "):
        return "☐ " + rest[4:]
    if rest.startswith("[x] ") or rest.startswith("[X] "):
        return "☑ " + rest[4:]
    return rest


def list_kind(marker: str) -> str:
    return "ol" if marker[:1].isdigit() else "ul"


def parse_list(lines: list[str], i: int) -> tuple[dict, int]:
    """Parse one list, including items nested by indent.

    A deeper marker starts a child list on the previous item (通关自测:
    numbered stem, then indented ``- A.`` options). Same-indent markers of
    the other kind end this list. A single blank line does not.
    """
    n = len(lines)
    first = LIST_RE.match(lines[i])
    if not first:
        raise RuntimeError("parse_list called on a non-list line")
    base = len(first.group(1).expandtabs(4))
    kind = list_kind(first.group(2))
    items: list[dict] = []
    while i < n:
        cur = lines[i]
        if not cur.strip():
            nxt = lines[i + 1] if i + 1 < n else ""
            nxt_m = LIST_RE.match(nxt)
            if nxt_m:
                indent = len(nxt_m.group(1).expandtabs(4))
                nxt_kind = list_kind(nxt_m.group(2))
                if indent > base or (indent == base and nxt_kind == kind):
                    i += 1
                    continue
            break
        lm = LIST_RE.match(cur)
        if lm:
            indent = len(lm.group(1).expandtabs(4))
            if indent > base:
                if not items:
                    break
                child, i = parse_list(lines, i)
                items[-1].setdefault("blocks", []).append(child)
                continue
            if indent < base:
                break
            marker = lm.group(2)
            if list_kind(marker) != kind:
                break
            rest = checkbox_text(lm.group(3).strip())
            num = int(marker[:-1]) if kind == "ol" else 0
            items.append({"n": num, "src": rest})
            i += 1
            continue
        if (
            items
            and (cur.startswith("  ") or cur.startswith("\t"))
            and not is_block_start(cur.strip())
        ):
            items[-1]["src"] = join_lines([items[-1]["src"], cur.strip()])
            i += 1
            continue
        break
    norm_items = []
    for idx, item in enumerate(items, start=1):
        entry: dict = {"inlines": parse_inlines(item["src"])}
        if kind == "ol":
            entry["n"] = item["n"] or idx
        if item.get("blocks"):
            entry["blocks"] = item["blocks"]
        norm_items.append(entry)
    return {"t": kind, "items": norm_items}, i


def parse_blocks(text: str) -> list[dict]:
    lines = text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    i = 0
    n = len(lines)
    blocks: list[dict] = []
    while i < n:
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        if line.startswith("<!--"):
            if "-->" not in line:
                i += 1
                while i < n and "-->" not in lines[i]:
                    i += 1
            i += 1
            continue
        if line.startswith("```"):
            info = line[3:].strip()
            lang = info.split()[0] if info else "text"
            i += 1
            buf: list[str] = []
            while i < n and not lines[i].startswith("```"):
                buf.append(lines[i])
                i += 1
            if i < n:
                i += 1
            blocks.append({"t": "code", "lang": lang, "code": "\n".join(buf)})
            continue
        if line.lower().startswith("<details"):
            buf = [line]
            if "</details>" not in line.lower():
                i += 1
                while i < n and "</details>" not in lines[i].lower():
                    buf.append(lines[i])
                    i += 1
                if i < n:
                    buf.append(lines[i])
            i += 1
            blocks.extend(parse_details("\n".join(buf)))
            continue
        if line.startswith(">"):
            buf = []
            while i < n and lines[i].startswith(">"):
                buf.append(lines[i])
                i += 1
            blocks.extend(parse_quote(buf))
            continue
        hm = HEADING_RE.match(line)
        if hm:
            level = 2 if len(hm.group(1)) == 2 else 3
            inlines = parse_inlines(hm.group(2).strip())
            blocks.append({"t": "h", "level": level, "text": plain(inlines)})
            i += 1
            continue
        if line.strip() in {"---", "***"}:
            i += 1
            continue
        if line.startswith("|"):
            rows: list[str] = []
            while i < n and lines[i].startswith("|"):
                rows.append(lines[i])
                i += 1
            parsed = [split_table_row(r) for r in rows if not TABLE_SEP_RE.match(r)]
            if parsed:
                blocks.append({"t": "table", "header": parsed[0], "rows": parsed[1:]})
            continue
        if LIST_RE.match(line):
            block, i = parse_list(lines, i)
            blocks.append(block)
            continue
        buf = [line]
        i += 1
        while i < n and lines[i].strip() and not is_block_start(lines[i]):
            buf.append(lines[i])
            i += 1
        blocks.append({"t": "p", "inlines": parse_inlines(join_lines(buf))})
    return blocks


def assign_ids(blocks: list[dict], toc: list[dict], counter: list[int]) -> None:
    for block in blocks:
        if block.get("t") == "h":
            counter[0] += 1
            hid = f"h-{counter[0]}"
            block["id"] = hid
            toc.append({"id": hid, "level": block["level"], "text": block["text"]})
        child = block.get("blocks")
        if isinstance(child, list):
            assign_ids(child, toc, counter)


def block_text(blocks: list[dict]) -> str:
    """Visible text for the build-time search index. Skips link URLs."""
    parts: list[str] = []
    for block in blocks:
        kind = block.get("t")
        if kind == "h":
            parts.append(block.get("text") or "")
        elif kind == "p":
            parts.append(plain(block.get("inlines") or []))
        elif kind in {"ul", "ol"}:
            for item in block.get("items") or []:
                parts.append(plain(item.get("inlines") or []))
                nested = item.get("blocks")
                if isinstance(nested, list):
                    parts.append(block_text(nested))
        elif kind == "diagram":
            continue
        elif kind == "code":
            if block.get("lang") == "mermaid":
                continue
            parts.append(block.get("code") or "")
        elif kind == "table":
            for row in [block.get("header") or [], *(block.get("rows") or [])]:
                for cell in row:
                    parts.append(plain(cell))
        elif kind in {"quote", "callout", "fold"}:
            parts.append(block_text(block.get("blocks") or []))
    return "\n".join(part for part in parts if part)


def title_parts(*values) -> list[str]:
    parts = []
    for value in values:
        if value is None:
            continue
        text = str(value).strip()
        if not text or text.lower() == "none":
            continue
        parts.append(text)
    return parts


def prose_from_blocks(blocks: list[dict]) -> str:
    """Snippet prose. Drops fenced code, diagrams, and 参考答案 folds."""
    parts: list[str] = []

    def walk(items: list[dict]) -> None:
        for block in items:
            kind = block.get("t")
            if kind in {"code", "fold", "diagram"}:
                continue
            if kind == "h":
                parts.append(block.get("text") or "")
            elif kind == "p":
                parts.append(plain(block.get("inlines") or []))
            elif kind in {"ul", "ol"}:
                for item in block.get("items") or []:
                    parts.append(plain(item.get("inlines") or []))
                    nested = item.get("blocks")
                    if isinstance(nested, list):
                        walk(nested)
            elif kind == "table":
                for cell in block.get("header") or []:
                    parts.append(plain(cell))
                for row in block.get("rows") or []:
                    for cell in row:
                        parts.append(plain(cell))
            elif kind in {"quote", "callout"}:
                walk(block.get("blocks") or [])

    walk(blocks)
    return "\n".join(part for part in parts if part.strip())


def code_from_blocks(blocks: list[dict]) -> str:
    """Fenced code for search. Skips mermaid source. One copy, not the prose."""
    parts: list[str] = []

    def walk(items: list[dict]) -> None:
        for block in items:
            kind = block.get("t")
            if kind == "code":
                if block.get("lang") == "mermaid":
                    continue
                text = block.get("code") or ""
                if text.strip():
                    parts.append(text)
                continue
            if kind in {"quote", "callout", "fold"}:
                walk(block.get("blocks") or [])
            elif kind in {"ul", "ol"}:
                for item in block.get("items") or []:
                    nested = item.get("blocks")
                    if isinstance(nested, list):
                        walk(nested)

    walk(blocks)
    return "\n".join(parts).lower()


def search_entry(doc: dict) -> dict:
    title = " ".join(title_parts(doc.get("titleZh"), doc.get("titleEn")))
    return {
        "id": doc["id"],
        "kind": doc["kind"],
        "topicId": doc["topicId"],
        "title": title,
        "path": doc["path"],
        "titleText": "\n".join(title_parts(doc.get("titleZh"), doc.get("titleEn"))).lower(),
        "prose": prose_from_blocks(doc["blocks"]),
        "code": code_from_blocks(doc["blocks"]),
    }


def first_summary(blocks: list[dict]) -> str:
    for block in blocks:
        if block.get("t") == "p":
            return plain(block.get("inlines") or []).strip()
    return ""


def parse_markdown(markdown: str) -> tuple[str, list[dict], list[dict]]:
    lines = markdown.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    title = ""
    body: list[str] = []
    seen_h1 = False
    for line in lines:
        if not seen_h1 and H1_RE.match(line) and not line.startswith("##"):
            title = H1_RE.match(line).group(1).strip()  # type: ignore[union-attr]
            title = re.sub(r"\s*\{#[^}]+\}\s*$", "", title).strip()
            seen_h1 = True
            continue
        body.append(line)
    blocks = parse_blocks("\n".join(body))
    toc: list[dict] = []
    assign_ids(blocks, toc, [0])
    return title, blocks, toc


def rel_posix(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def whitelist_paths() -> list[str]:
    data = json.loads(SELECTION.read_text(encoding="utf-8"))
    included = data.get("included")
    if not isinstance(included, list) or data.get("documentCount") != len(included):
        raise SystemExit(f"{SELECTION.name} documentCount does not match included")
    if len(included) != len(set(included)):
        raise SystemExit(f"{SELECTION.name} repeats a path")
    return list(included)


def assert_whitelist(docs: dict[str, dict], rows: list[dict]) -> None:
    got = [doc["path"] for doc in docs.values()]
    want = whitelist_paths()
    expected = included_paths(rows)
    if got != expected or want != expected:
        raise SystemExit(
            "catalog drifted from the site tables or content-selection.json\n"
            f"catalog {len(got)} selection {len(want)} site {len(expected)}"
        )


def load_doc(path: Path, *, doc_id: str, kind: str, topic_id: str, num: str) -> dict:
    markdown = path.read_text(encoding="utf-8")
    title, blocks, toc = parse_markdown(markdown)
    title_zh = site_catalog.strip_gloss(title)
    title_en = None
    if not title_zh:
        raise SystemExit(f"missing H1: {path}")
    han = count_han(markdown)
    return {
        "id": doc_id,
        "kind": kind,
        "topicId": topic_id,
        "num": num,
        "titleZh": title_zh,
        "titleEn": title_en,
        "summary": first_summary(blocks),
        "minutes": minutes_for(han),
        "han": han,
        "path": rel_posix(path),
        "packageId": topic_id,
        "blocks": blocks,
        "toc": toc,
    }


def build_catalog() -> dict:
    rows = homepage_topics()
    docs: dict[str, dict] = {}
    roadmap = load_doc(
        ROOT / ROADMAP_PATH,
        doc_id="roadmap",
        kind="roadmap",
        topic_id="roadmap",
        num="",
    )
    docs[roadmap["id"]] = roadmap

    groups: dict[str, dict] = {}
    for topic in rows:
        if topic["id"] == "roadmap":
            continue
        readme = ROOT / "topics" / topic["id"] / "README.md"
        topic_doc = load_doc(
            readme,
            doc_id=topic["id"],
            kind="topic",
            topic_id=topic["id"],
            num=topic["num"],
        )
        docs[topic_doc["id"]] = topic_doc
        chapters = []
        for num, slug in topic["chapters"]:
            path = ROOT / "topics" / topic["id"] / slug / "README.md"
            chapter = load_doc(
                path,
                doc_id=f"{topic['id']}/{slug}",
                kind="chapter",
                topic_id=topic["id"],
                num=num,
            )
            docs[chapter["id"]] = chapter
            chapters.append(
                {
                    "id": chapter["id"],
                    "num": chapter["num"],
                    "titleZh": chapter["titleZh"],
                    "titleEn": chapter["titleEn"],
                    "summary": chapter["summary"],
                    "minutes": chapter["minutes"],
                    "path": chapter["path"],
                }
            )
        card = {
            "id": topic["id"],
            "num": topic["num"],
            "titleZh": topic["title_zh"],
            "titleEn": topic["title_en"],
            "blurb": topic["blurb"],
            "status": topic["status"],
            "statusLabel": topic["status_label"],
            "packageId": topic["id"],
            "summary": topic_doc["summary"],
            "count": len(chapters),
            "chapters": chapters,
        }
        group = groups.setdefault(
            topic["group"],
            {"id": topic["group"], "label": f"// {topic['group']}", "topics": []},
        )
        group["topics"].append(card)

    assert_whitelist(docs, rows)
    diagram_stats = render_mermaid.attach_diagrams(docs)

    return {
        "version": "2026.11",
        "docCount": len(docs),
        "groups": list(groups.values()),
        "roadmap": {
            "id": roadmap["id"],
            "num": roadmap["num"],
            "titleZh": roadmap["titleZh"],
            "titleEn": roadmap["titleEn"],
            "summary": roadmap["summary"],
            "minutes": roadmap["minutes"],
            "path": roadmap["path"],
            "packageId": "roadmap",
        },
        "docs": docs,
        "search": [search_entry(doc) for doc in docs.values()],
        "_diagrams": diagram_stats,
    }


def json_module(export_name: str, payload: dict) -> str:
    # JSON.parse keeps the generated module typed as `any` so `tsc` does not
    # infer a giant literal. Content is still static data, not a remote fetch.
    encoded = json.dumps(payload, ensure_ascii=False, separators=(",", ":"))
    encoded = (
        encoded.replace("\u2028", "\\u2028")
        .replace("\u2029", "\\u2029")
        .replace("<", "\\u003c")
    )
    literal = json.dumps(encoded, ensure_ascii=False)
    return (
        "/* Generated by scripts/build_miniapp_content.py. Do not edit. */\n"
        f"export const {export_name} = JSON.parse("
        + literal
        + ");\n"
    )


def slim_doc(doc: dict) -> dict:
    """Main-package copy. Bodies live in the topic subpackage."""
    kept = {key: value for key, value in doc.items() if key not in {"blocks", "toc"}}
    kept["blocks"] = []
    kept["toc"] = []
    return kept


def main_payload(catalog: dict) -> dict:
    return {
        "version": catalog["version"],
        "docCount": catalog["docCount"],
        "groups": catalog["groups"],
        "roadmap": catalog["roadmap"],
        "docs": {doc_id: slim_doc(doc) for doc_id, doc in catalog["docs"].items()},
        "search": catalog["search"],
    }


def package_payload(catalog: dict, package_id: str) -> dict:
    docs = {}
    for doc in catalog["docs"].values():
        if doc.get("packageId") != package_id:
            continue
        docs[doc["id"]] = {"blocks": doc["blocks"], "toc": doc["toc"]}
    if not docs:
        raise SystemExit(f"package {package_id} has no bodies")
    return {"id": package_id, "docs": docs}


def render_ts(catalog: dict) -> str:
    return json_module("CATALOG", main_payload(catalog))


def render_package(catalog: dict, package_id: str) -> str:
    return json_module("CONTENT", package_payload(catalog, package_id))


def render_packages_ts(ids: list[str] | None = None) -> str:
    ids = ids if ids is not None else package_ids()
    cases = "\n".join(
        f'    case "{package_id}":\n'
        f'      return require.async("../packages/{package_id}/content").then(asPack);'
        for package_id in ids
    )
    return (
        'import type { Block, TocItem } from "./types";\n'
        "\n"
        "export interface ChapterBody {\n"
        "  blocks: Block[];\n"
        "  toc: TocItem[];\n"
        "}\n"
        "\n"
        "export interface ChapterPack {\n"
        "  id: string;\n"
        "  docs: Record<string, ChapterBody>;\n"
        "}\n"
        "\n"
        "type Loaded = ChapterPack & { CONTENT?: ChapterPack };\n"
        "\n"
        "function asPack(mod: Loaded): ChapterPack {\n"
        "  const pack = mod && mod.CONTENT ? mod.CONTENT : mod;\n"
        "  if (!pack || !pack.docs) {\n"
        "    throw new Error(\"chapter pack missing\");\n"
        "  }\n"
        "  return pack;\n"
        "}\n"
        "\n"
        "const loading = new Map<string, Promise<ChapterPack>>();\n"
        "\n"
        "function requestPack(packageId: string): Promise<ChapterPack> {\n"
        "  // Paths are string literals so the miniprogram bundler can see each subpackage.\n"
        "  switch (packageId) {\n"
        f"{cases}\n"
        "    default:\n"
        "      return Promise.reject(new Error(\"unknown chapter package\"));\n"
        "  }\n"
        "}\n"
        "\n"
        "/** Download a topic subpackage. Repeated calls share one in-flight request. */\n"
        "export function loadChapterPack(packageId: string): Promise<ChapterPack> {\n"
        "  const existing = loading.get(packageId);\n"
        "  if (existing) return existing;\n"
        "  const pending = requestPack(packageId).catch((error: unknown) => {\n"
        "    loading.delete(packageId);\n"
        "    throw error;\n"
        "  });\n"
        "  loading.set(packageId, pending);\n"
        "  return pending;\n"
        "}\n"
    )


def package_dir(package_id: str) -> Path:
    return ROOT / "miniprogram" / "packages" / package_id


def write_package_stub(package_id: str) -> None:
    dest = package_dir(package_id)
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "index.ts").write_text("Page({});\n", encoding="utf-8")
    (dest / "index.wxml").write_text("<view></view>\n", encoding="utf-8")
    (dest / "index.wxss").write_text("", encoding="utf-8")
    (dest / "index.json").write_text(
        '{ "navigationBarTitleText": "大蒜技术栈" }\n',
        encoding="utf-8",
    )


def main() -> None:
    rows = homepage_topics()
    selection = selection_document(rows)
    SELECTION.write_text(
        json.dumps(selection, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    catalog = build_catalog()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(render_ts(catalog), encoding="utf-8")
    PACKAGES_TS.write_text(render_packages_ts(package_ids()), encoding="utf-8")
    for package_id in package_ids():
        write_package_stub(package_id)
        content = package_dir(package_id) / "content.ts"
        content.write_text(render_package(catalog, package_id), encoding="utf-8")
    stats = catalog.get("_diagrams") or {}
    print(
        f"wrote {OUT.relative_to(ROOT)} ({catalog['docCount']} docs, "
        f"{len(package_ids())} topic packages, "
        f"{stats.get('count', 0)} diagrams, {stats.get('bytes', 0)} png bytes, "
        f"{stats.get('failures', 0)} render failures)"
    )


if __name__ == "__main__":
    sys.exit(main())
