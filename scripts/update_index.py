#!/usr/bin/env python3
"""Regenera a tabela de índice de estudos no README.md a partir do frontmatter YAML."""

from __future__ import annotations

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
STUDIES_DIR = ROOT / "estudos"
README_PATH = ROOT / "README.md"

START_MARKER = "<!-- STUDIES_INDEX_START -->"
END_MARKER = "<!-- STUDIES_INDEX_END -->"


def parse_frontmatter(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    match = re.match(r"^---\s*\r?\n(.*?)\r?\n---\s*\r?\n", text, re.DOTALL)
    meta: dict[str, str] = {}
    if not match:
        return meta

    for line in match.group(1).splitlines():
        if ":" not in line or line.startswith((" ", "\t", "-")):
            continue
        key, raw_value = line.split(":", 1)
        value = raw_value.split("#", 1)[0].strip().strip('"').strip("'")
        meta[key.strip()] = value
    return meta


def collect_studies() -> list[dict[str, str]]:
    studies: list[dict[str, str]] = []
    if not STUDIES_DIR.exists():
        return studies

    for md_file in STUDIES_DIR.rglob("*.md"):
        meta = parse_frontmatter(md_file)
        rel_path = md_file.relative_to(ROOT).as_posix()
        date_str = meta.get("date") or md_file.stem[:10]
        title = meta.get("title") or md_file.stem
        category = meta.get("category") or "Geral"
        studies.append(
            {
                "date": date_str,
                "title": title,
                "category": category,
                "path": rel_path,
            }
        )

    studies.sort(key=lambda item: (item["date"], item["path"]), reverse=True)
    return studies


def render_table(studies: list[dict[str, str]]) -> str:
    if not studies:
        return "_Nenhum estudo publicado ainda. O primeiro estudo será adicionado via Pull Request._"

    lines = [
        f"Total de estudos publicados: **{len(studies)}**",
        "",
        "| Data | Categoria | Estudo |",
        "| :--- | :--- | :--- |",
    ]
    for s in studies:
        safe_title = s["title"].replace("|", "\\|")
        lines.append(f"| `{s['date']}` | {s['category']} | [{safe_title}]({s['path']}) |")
    return "\n".join(lines)


def update_readme() -> None:
    content = README_PATH.read_text(encoding="utf-8")
    if START_MARKER not in content or END_MARKER not in content:
        raise SystemExit(f"Marcadores {START_MARKER} / {END_MARKER} não encontrados no README.md")

    studies = collect_studies()
    table = render_table(studies)
    pattern = re.compile(
        rf"{re.escape(START_MARKER)}.*?{re.escape(END_MARKER)}",
        re.DOTALL,
    )
    updated = pattern.sub(f"{START_MARKER}\n{table}\n{END_MARKER}", content, count=1)
    README_PATH.write_text(updated, encoding="utf-8")
    print(f"README.md atualizado com {len(studies)} estudo(s).")


if __name__ == "__main__":
    update_readme()
