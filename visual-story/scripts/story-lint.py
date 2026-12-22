#!/usr/bin/env python3
"""
Deterministic craft linter for visual-story deliverables (Python 3 stdlib only).

Checks HTML, CSS, JS, TS, and JSON story/deck/film/scheme/scroll/world files in <0.1s:
  1. LINT-HEDGE              - Hedging/caveat words (RU & EN) in visible copy
  2. LINT-TITLE-PERIOD       - Trailing period '.' on display titles
  3. LINT-QR-FILLER          - Redundant instructions near QR codes
  4. LINT-BANNED-FONT        - Banned 'Unbounded' typeface
  5. LINT-TRANSITION-ALL     - 'transition: all' or 'transition-property: all'
  6. LINT-BORDER-LEFT-STRIPE - Colored 'border-left' >= 3px callout stripe cliché
  7. LINT-BARE-METRIC        - Bare standalone KPI/stat numbers without noun/unit
  8. LINT-WORD-CEILING       - Visible word/char ceiling per beat by mode

Usage:
  python3 story-lint.py [--mode auto|deck|keynote|film|scheme|scroll|world] <path> [<path> ...]
"""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
from pathlib import Path
from typing import Iterable

SCAN_EXTS = {".html", ".htm", ".css", ".js", ".ts", ".json"}
SKIP_DIRS = {".git", "node_modules", ".scratch", ".dist", "dist", "vendor", "__pycache__"}

HEDGE_WORDS_EN = (
    "approximately",
    "roughly",
    "arguably",
    "sort of",
    "kind of",
    "maybe",
    "perhaps",
)
HEDGE_WORDS_RU = (
    "примерно",
    "около",
    "возможно",
    "вероятно",
    "кажется",
    "по сути",
    "как бы",
)
HEDGE_RE = re.compile(
    r"(?iu)(?<!\w)(" + "|".join(re.escape(w) for w in (*HEDGE_WORDS_EN, *HEDGE_WORDS_RU)) + r")(?!\w)"
)

QR_FILLER_PHRASES = (
    "отсканируйте",
    "наведите камеру",
    "scan the qr",
    "scan qr",
    "scan me",
    "point your camera",
)
QR_FILLER_RE = re.compile(
    r"(?iu)(" + "|".join(re.escape(p) for p in QR_FILLER_PHRASES) + r")"
)

BANNED_FONT_RE = re.compile(r"(?i)\bUnbounded\b")
TRANSITION_ALL_RE = re.compile(r"(?i)\btransition(?:-property)?\s*:\s*[^;{}]*\ball\b")
BORDER_LEFT_STRIPE_RE = re.compile(
    r"(?i)\bborder-left\s*:\s*([3-9]|[1-9]\d+)px\s+solid\s+(?!transparent\b|none\b|inherit\b)([^;{}]+)"
)

TAG_RE = re.compile(r"<[^>]+>")
WORD_RE = re.compile(r"[A-Za-zА-Яа-яЁё0-9]+(?:[-'][A-Za-zА-Яа-яЁё0-9]+)*")


class Violation:
    def __init__(self, path: Path, loc: str, rule: str, detail: str, fix: str):
        self.path = path
        self.loc = loc
        self.rule = rule
        self.detail = detail
        self.fix = fix

    def format(self) -> str:
        return f"FAIL [{self.rule}] {self.path}:{self.loc} — {self.detail}\n  Fix: {self.fix}"


def strip_html(text: str) -> str:
    return html.unescape(TAG_RE.sub(" ", text)).strip()


def count_words(text: str) -> int:
    return len(WORD_RE.findall(text))


def line_of_offset(content: str, offset: int) -> int:
    return content.count("\n", 0, offset) + 1


def detect_mode(files: list[Path]) -> str:
    combined = ""
    for f in files:
        if f.suffix.lower() in {".html", ".htm", ".js", ".ts", ".json"}:
            try:
                combined += f.read_text(encoding="utf-8", errors="ignore")[:8000] + "\n"
            except OSError:
                pass
    if "FILM_SCENES" in combined:
        return "film"
    if "const STOPS" in combined and "CameraPath" in combined:
        return "world"
    if "const ZONES" in combined and "const STEPS" in combined:
        return "scheme"
    if "data-tr=" in combined:
        return "deck"
    if "const SLIDES" in combined or "slide__title" in combined:
        return "keynote"
    if "scroll-step" in combined or "data-scroll" in combined or "chapterProgress" in combined:
        return "scroll"
    return "deck"


def strip_css_comments(text: str) -> str:
    return re.sub(r"/\*.*?\*/", lambda m: "\n" * m.group(0).count("\n"), text, flags=re.DOTALL)


def check_css_rules(path: Path, raw: str, violations: list[Violation]) -> None:
    cleaned = strip_css_comments(raw)
    for m in BANNED_FONT_RE.finditer(cleaned):
        violations.append(
            Violation(
                path,
                f"L{line_of_offset(cleaned, m.start())}",
                "LINT-BANNED-FONT",
                "Banned typeface 'Unbounded' referenced",
                "Replace 'Unbounded' with a disciplined grotesque (e.g., Manrope or Oswald).",
            )
        )
    for m in TRANSITION_ALL_RE.finditer(cleaned):
        violations.append(
            Violation(
                path,
                f"L{line_of_offset(cleaned, m.start())}",
                "LINT-TRANSITION-ALL",
                f"Found '{m.group(0).strip()}' (triggers layout thrashing)",
                "Animate explicit compositor-only properties such as 'transition: transform 350ms ..., opacity 350ms ...'.",
            )
        )
    for m in BORDER_LEFT_STRIPE_RE.finditer(cleaned):
        violations.append(
            Violation(
                path,
                f"L{line_of_offset(cleaned, m.start())}",
                "LINT-BORDER-LEFT-STRIPE",
                f"Colored left callout stripe detected ('{m.group(0).strip()}')",
                "Remove vertical border-left accent stripes; separate blocks with whitespace, hairline dividers, or typography.",
            )
        )


def check_text_common(path: Path, loc: str, visible_text: str, violations: list[Violation]) -> None:
    if not visible_text:
        return
    for m in HEDGE_RE.finditer(visible_text):
        violations.append(
            Violation(
                path,
                loc,
                "LINT-HEDGE",
                f"Hedging/caveat word '{m.group(1)}' in visible copy",
                "State the verified claim directly; move caveats or nuance into speaker notes.",
            )
        )
    for m in QR_FILLER_RE.finditer(visible_text):
        violations.append(
            Violation(
                path,
                loc,
                "LINT-QR-FILLER",
                f"Redundant QR instruction '{m.group(1)}'",
                "Remove QR instructions; keep only the QR code and a 1-3 word destination title/domain.",
            )
        )


def check_title_period(path: Path, loc: str, title_text: str, violations: list[Violation]) -> None:
    clean = title_text.strip()
    if clean.endswith(".") and not clean.endswith("..."):
        violations.append(
            Violation(
                path,
                loc,
                "LINT-TITLE-PERIOD",
                f"Trailing period in display title: '{clean}'",
                "Remove the trailing period from display headlines.",
            )
        )


def check_bare_metrics_html(path: Path, html_text: str, violations: list[Violation]) -> None:
    # Inspect stat/kpi/metric containers for standalone numbers with no noun/unit
    stat_re = re.compile(
        r"""<(?P<tag>div|span|p|strong|b|dd|td)\b[^>]*\bclass\s*=\s*["'][^"']*\b(?:kpi|stat|metric|big-num|monument-num|kpi-value|stat-value)\b[^"']*["'][^>]*>(?P<body>.*?)</(?P=tag)>""",
        re.IGNORECASE | re.DOTALL,
    )
    for m in stat_re.finditer(html_text):
        body = strip_html(m.group("body"))
        # If the block contains ONLY digits/punctuation/percent/plus/minus with no letters (noun/unit)
        if body and re.fullmatch(r"[\d\s.,+\-–—/×x%$€£]+", body):
            # Look ahead briefly to see if a sibling label/unit sits immediately inside the same parent
            after = html_text[m.end() : m.end() + 180]
            has_sibling_label = bool(
                re.search(
                    r"""class\s*=\s*["'][^"']*\b(?:label|unit|caption|sub|desc|noun)\b""",
                    after,
                    re.IGNORECASE,
                )
            )
            if not has_sibling_label:
                violations.append(
                    Violation(
                        path,
                        f"L{line_of_offset(html_text, m.start())}",
                        "LINT-BARE-METRIC",
                        f"Bare standalone metric '{body}' without an adjacent noun/unit",
                        "Pair every number with its noun, unit, and context (e.g., '38ms checkout p99').",
                    )
                )


def lint_html(path: Path, raw: str, mode: str, violations: list[Violation]) -> None:
    # Check inline styles and <style> blocks
    check_css_rules(path, raw, violations)

    # Remove <script>, <style>, HTML comments, and speaker-notes <aside id="notes">
    visible_doc = re.sub(r"<!--.*?-->", "", raw, flags=re.DOTALL)
    visible_doc = re.sub(r"<script\b[^>]*>.*?</script>", "", visible_doc, flags=re.IGNORECASE | re.DOTALL)
    visible_doc = re.sub(r"<style\b[^>]*>.*?</style>", "", visible_doc, flags=re.IGNORECASE | re.DOTALL)
    visible_doc = re.sub(
        r"""<aside\b[^>]*(?:id|class)\s*=\s*["'][^"']*notes[^"']*["'][^>]*>.*?</aside>""",
        "",
        visible_doc,
        flags=re.IGNORECASE | re.DOTALL,
    )
    visible_doc = re.sub(
        r"""<nav\b[^>]*(?:id|class)\s*=\s*["'][^"']*help[^"']*["'][^>]*>.*?</nav>""",
        "",
        visible_doc,
        flags=re.IGNORECASE | re.DOTALL,
    )

    # Check headings <h1>, <h2>
    for m in re.finditer(r"<h[12]\b[^>]*>(.*?)</h[12]>", visible_doc, flags=re.IGNORECASE | re.DOTALL):
        t = strip_html(m.group(1))
        loc = f"L{line_of_offset(raw, raw.find(m.group(0))) if m.group(0) in raw else 1}"
        check_title_period(path, loc, t, violations)

    check_bare_metrics_html(path, visible_doc, violations)

    # Check per-beat containers
    beat_selectors = {
        "deck": (r"""<section\b[^>]*class\s*=\s*["'][^"']*\bslide\b[^"']*["'][^>]*>(.*?)</section>""", 28, "slide"),
        "keynote": (r"""<section\b[^>]*class\s*=\s*["'][^"']*\bslide\b[^"']*["'][^>]*>(.*?)</section>""", 25, "slide"),
        "scroll": (r"""<(?:section|article|div)\b[^>]*class\s*=\s*["'][^"']*\b(?:step|scroll-step|beat)\b[^"']*["'][^>]*>(.*?)</(?:section|article|div)>""", 65, "scroll step"),
        "scheme": (r"""<div\b[^>]*class\s*=\s*["'][^"']*\b(?:node|tile)\b[^"']*["'][^>]*>(.*?)</div>""", 35, "map node"),
        "world": (r"""(?!)""", 25, "stop"),  # the text of a world lives in STOPS, not in HTML
        "film": (r"""<(?:div|p|span)\b[^>]*class\s*=\s*["'][^"']*\bcaption\b[^"']*["'][^>]*>(.*?)</(?:div|p|span)>""", 85, "caption"),
    }
    pat, limit, label = beat_selectors[mode]
    beats = list(re.finditer(pat, visible_doc, flags=re.IGNORECASE | re.DOTALL))

    if beats:
        for idx, m in enumerate(beats, 1):
            text = strip_html(m.group(1))
            loc = f"{label}#{idx}"
            check_text_common(path, loc, text, violations)
            if mode == "film":
                if len(text) > limit:
                    violations.append(
                        Violation(
                            path,
                            loc,
                            "LINT-WORD-CEILING",
                            f"Caption length {len(text)} chars exceeds {limit}-char ceiling",
                            "Trim caption to one crisp line (<= 85 characters).",
                        )
                    )
            else:
                wc = count_words(text)
                if wc > limit:
                    violations.append(
                        Violation(
                            path,
                            loc,
                            "LINT-WORD-CEILING",
                            f"{label.capitalize()} has {wc} visible words (ceiling for '{mode}' mode is {limit})",
                            f"Cut filler or move prose into speaker notes until visible copy is <= {limit} words.",
                        )
                    )
    else:
        # Check whole visible body for hedging / QR filler even when slides are JS-rendered
        body_m = re.search(r"<body\b[^>]*>(.*?)</body>", visible_doc, flags=re.IGNORECASE | re.DOTALL)
        body_text = strip_html(body_m.group(1) if body_m else visible_doc)
        check_text_common(path, "body", body_text, violations)


def extract_js_array_blocks(raw: str, array_name: str) -> list[tuple[int, str]]:
    """Extract top-level {...} object literals inside `const <array_name> = [ ... ];`."""
    m = re.search(rf"\b(?:const|let|var)\s+{array_name}\s*=\s*\[", raw)
    if not m:
        return []
    i = m.end()
    n = len(raw)
    blocks: list[tuple[int, str]] = []
    depth = 0
    obj_start = -1
    in_str: str | None = None
    escaped = False

    while i < n:
        ch = raw[i]
        if in_str:
            if escaped:
                escaped = False
            elif ch == "\\":
                escaped = True
            elif ch == in_str:
                in_str = None
        else:
            if ch in ("'", '"', "`"):
                in_str = ch
            elif ch == "/" and i + 1 < n and raw[i + 1] == "/":
                nl = raw.find("\n", i)
                i = n if nl == -1 else nl
            elif ch == "/" and i + 1 < n and raw[i + 1] == "*":
                end = raw.find("*/", i + 2)
                i = n if end == -1 else end + 1
            elif ch == "{":
                if depth == 0:
                    obj_start = i
                depth += 1
            elif ch == "}":
                depth -= 1
                if depth == 0 and obj_start != -1:
                    blocks.append((obj_start, raw[obj_start : i + 1]))
                    obj_start = -1
            elif ch == "]" and depth == 0:
                break
        i += 1
    return blocks


def extract_string_literals(js_snippet: str) -> list[str]:
    out: list[str] = []
    for m in re.finditer(r"""(['"])((?:\\.|(?!\1).)*)\1""", js_snippet):
        out.append(m.group(2))
    return out


def lint_js_slides(path: Path, raw: str, mode: str, violations: list[Violation]) -> None:
    if BANNED_FONT_RE.search(raw):
        m = BANNED_FONT_RE.search(raw)
        violations.append(
            Violation(
                path,
                f"L{line_of_offset(raw, m.start())}",
                "LINT-BANNED-FONT",
                "Banned typeface 'Unbounded' referenced in JS",
                "Replace 'Unbounded' with Manrope, Oswald, or another clean grotesque.",
            )
        )

    # 1) Keynote / Deck SLIDES array
    slides = extract_js_array_blocks(raw, "SLIDES")
    if slides:
        word_limit = 25 if mode == "keynote" else 28
        for idx, (offset, block) in enumerate(slides, 1):
            loc = f"slide#{idx}(L{line_of_offset(raw, offset)})"
            # Remove speaker notes field before visible copy checks
            visible_block = re.sub(
                r"""\bnotes\s*:\s*(['"`])(?:\\.|(?!\1).)*\1\s*,?""",
                "",
                block,
                flags=re.DOTALL,
            )
            # Check title trailing period
            tm = re.search(r"""\btitle\s*:\s*(['"])((?:\\.|(?!\1).)*)\1""", visible_block)
            if tm:
                title_clean = strip_html(tm.group(2))
                check_title_period(path, loc, title_clean, violations)

            # Collect visible text fields (skip metadata keys: theme, kind, img, hud, shot, data)
            visible_texts: list[str] = []
            for key in ("title", "lead", "formula", "foot"):
                km = re.search(rf"""\b{key}\s*:\s*(['"])((?:\\.|(?!\1).)*)\1""", visible_block)
                if km:
                    visible_texts.append(strip_html(km.group(2)))

            for arr_key in ("list", "steps", "cols", "table", "grid", "joke"):
                am = re.search(rf"\b{arr_key}\s*:\s*(\[[\s\S]*?\]|\{{[\s\S]*?\}})\s*(?:,|\}})", visible_block)
                if am:
                    for s in extract_string_literals(am.group(1)):
                        if s not in ("head", "rows"):
                            visible_texts.append(strip_html(s))

            # Check QR captions (2nd element in [id, label, domain])
            qm = re.search(r"\bqr\s*:\s*(\[[\s\S]*?\])\s*(?:,|\})", visible_block)
            if qm:
                for s in extract_string_literals(qm.group(1)):
                    check_text_common(path, loc, strip_html(s), violations)

            joined = " ".join(t for t in visible_texts if t)
            check_text_common(path, loc, joined, violations)
            wc = count_words(joined)
            if wc > word_limit:
                violations.append(
                    Violation(
                        path,
                        loc,
                        "LINT-WORD-CEILING",
                        f"Slide has {wc} visible words (ceiling for '{mode}' mode is {word_limit})",
                        f"Tighten slide copy or move prose into 'notes' until visible words <= {word_limit}.",
                    )
                )

    # 2) Motion film captions: caps: [[0.6, 'Caption text', ...], ...]
    if "FILM_SCENES" in raw or "caps:" in raw:
        for m in re.finditer(r"\bcaps\s*:\s*\[([\s\S]*?)\]\s*,", raw):
            cap_block = m.group(1)
            for cm in re.finditer(r"""\[\s*[\d.]+\s*,\s*(['"])((?:\\.|(?!\1).)*)\1""", cap_block):
                cap = strip_html(cm.group(2))
                loc = f"L{line_of_offset(raw, m.start() + cm.start())}"
                check_text_common(path, loc, cap, violations)
                if len(cap) > 85:
                    violations.append(
                        Violation(
                            path,
                            loc,
                            "LINT-WORD-CEILING",
                            f"Film caption is {len(cap)} chars (ceiling is 85)",
                            "Shorten caption to a single crisp line <= 85 characters.",
                        )
                    )

    # 3) Interactive system map nodes: const N = [...]
    nodes = extract_js_array_blocks(raw, "N")
    if nodes and mode == "scheme":
        for idx, (offset, block) in enumerate(nodes, 1):
            loc = f"node#{idx}(L{line_of_offset(raw, offset)})"
            # Exclude popover detail 'd' from visible overview count
            vis = re.sub(r"""\bd\s*:\s*(['"`])(?:\\.|(?!\1).)*\1\s*,?""", "", block, flags=re.DOTALL)
            texts = [strip_html(s) for s in extract_string_literals(vis)]
            joined = " ".join(texts)
            check_text_common(path, loc, joined, violations)
            wc = count_words(joined)
            if wc > 35:
                violations.append(
                    Violation(
                        path,
                        loc,
                        "LINT-WORD-CEILING",
                        f"Map node has {wc} visible words (ceiling is 35)",
                        "Move detailed explanation into popover field 'd' or semantic zoom 'micro'.",
                    )
                )


    # 4) World stops: const STOPS = [{ t, title, text }], plus words typed straight into the scene
    if mode == "world":
        for idx, (offset, block) in enumerate(extract_js_array_blocks(raw, "STOPS"), 1):
            loc = f"stop#{idx}(L{line_of_offset(raw, offset)})"
            visible = re.sub(r"""\b(?:chapter|notes)\s*:\s*(['"`])(?:\\.|(?!\1).)*\1\s*,?""", "", block, flags=re.DOTALL)
            texts = [strip_html(s) for s in extract_string_literals(visible)]
            for t in texts:
                check_title_period(path, loc, t, violations)
            joined = " ".join(texts)
            check_text_common(path, loc, joined, violations)
            wc = count_words(joined)
            if wc > 25:
                violations.append(
                    Violation(
                        path,
                        loc,
                        "LINT-WORD-CEILING",
                        f"Stop has {wc} visible words (ceiling for 'world' mode is 25)",
                        "The speaker says the rest. Split the thought into two stops or move prose into 'notes'.",
                    )
                )
        for m in re.finditer(r"new Words\(([^;]*?)\)", raw):
            for t in extract_string_literals(m.group(1).split("{")[0]):
                loc = f"L{line_of_offset(raw, m.start())}"
                check_title_period(path, loc, t, violations)
                check_text_common(path, loc, t, violations)


def lint_json(path: Path, raw: str, mode: str, violations: list[Violation]) -> None:
    try:
        data = json.loads(raw)
    except json.JSONDecodeError:
        return
    items = data if isinstance(data, list) else data.get("slides") or data.get("steps") or []
    if not isinstance(items, list):
        return
    limit = {"deck": 28, "keynote": 25, "scroll": 65, "scheme": 35, "film": 85, "world": 25}.get(mode, 28)
    for idx, item in enumerate(items, 1):
        if not isinstance(item, dict):
            continue
        loc = f"item#{idx}"
        title = item.get("title")
        if isinstance(title, str):
            check_title_period(path, loc, strip_html(title), violations)
        parts: list[str] = []
        for k, v in item.items():
            if k in ("notes", "theme", "kind", "img", "id"):
                continue
            if isinstance(v, str):
                parts.append(strip_html(v))
            elif isinstance(v, list):
                for sub in v:
                    if isinstance(sub, str):
                        parts.append(strip_html(sub))
        joined = " ".join(parts)
        check_text_common(path, loc, joined, violations)
        if mode != "film":
            wc = count_words(joined)
            if wc > limit:
                violations.append(
                    Violation(
                        path,
                        loc,
                        "LINT-WORD-CEILING",
                        f"Item has {wc} visible words (ceiling for '{mode}' is {limit})",
                        f"Tighten visible copy to <= {limit} words.",
                    )
                )


def collect_files(targets: Iterable[str]) -> list[Path]:
    files: list[Path] = []
    for t in targets:
        p = Path(t)
        if not p.exists():
            print(f"ERROR: path not found: {p}", file=sys.stderr)
            sys.exit(2)
        if p.is_file():
            files.append(p)
        else:
            for f in sorted(p.rglob("*")):
                if f.is_file() and f.suffix.lower() in SCAN_EXTS:
                    rel_parts = f.relative_to(p).parts[:-1]
                    if not any(part in SKIP_DIRS for part in rel_parts):
                        files.append(f)
    return files


def main() -> int:
    parser = argparse.ArgumentParser(description="Deterministic visual-story craft linter")
    parser.add_argument(
        "--mode",
        choices=("auto", "deck", "keynote", "film", "scheme", "scroll", "world"),
        default="auto",
        help="Format mode controlling word/char ceilings (default: auto)",
    )
    parser.add_argument("paths", nargs="+", help="File(s) or directory(ies) to lint")
    args = parser.parse_args()

    files = collect_files(args.paths)
    if not files:
        print("WARN: no matching HTML/CSS/JS/TS/JSON files found.")
        return 0

    mode = detect_mode(files) if args.mode == "auto" else args.mode
    violations: list[Violation] = []

    for f in files:
        raw = f.read_text(encoding="utf-8", errors="ignore")
        ext = f.suffix.lower()
        if ext in (".html", ".htm"):
            lint_html(f, raw, mode, violations)
        elif ext == ".css":
            check_css_rules(f, raw, violations)
        elif ext in (".js", ".ts"):
            lint_js_slides(f, raw, mode, violations)
        elif ext == ".json":
            lint_json(f, raw, mode, violations)

    if violations:
        for v in violations:
            print(v.format())
        print(f"\nFAIL: {len(violations)} violation(s) across {len(files)} file(s) [mode={mode}]")
        return 1

    print(f"PASS: 0 violations across {len(files)} file(s) [mode={mode}]")
    return 0


if __name__ == "__main__":
    sys.exit(main())
