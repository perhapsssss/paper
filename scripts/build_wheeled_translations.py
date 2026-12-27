"""Rebuild only the four CC BY readers from their reviewed alignments."""
import html
import json
import re
from pathlib import Path

import build_aligned_paper_reader as builder


def rebuild(d):
    p = json.loads((d / "paper-meta.json").read_text(encoding="utf-8"))
    if p["license_url"] != "https://creativecommons.org/licenses/by/4.0/":
        raise ValueError(p["id"])
    builder.build(d)

    path = d / "translation-reading.html"
    page = path.read_text(encoding="utf-8")
    page = page.replace(
        "</style>", '</style><link rel="stylesheet" href="../../assets/aligned-biped.css">'
    ).replace(
        '<button onclick="window.print()">',
        '<a class="tool" href="../../index.html?tag=双轮足#library">返回论文库</a>'
        '<button onclick="window.print()">',
    )
    page = page.replace(
        "中文译读 · ", html.escape(p["title_original"]) + "<br>" + p["version"] + " · 中文全文翻译 · "
    ).replace(
        "正文译为中文，公式和原图保留",
        "本站依原版译为简体中文，调整段落与浮动图表位置。原文、公式、图表和参考文献以 PDF 分区影印，"
        "保留图内英文。译文同许可。点击影印可放大。",
    )
    page = re.sub(
        r'<div class="source-left ">([^<>]+)</div><div class="translation-right ">([^<>]+)</div>',
        r'<div class="source-left "><strong>\1</strong></div>'
        r'<div class="translation-right "><strong>\2</strong></div>',
        page,
    )
    # The shared template wraps the abstract in one paragraph. P21 has a separate practitioner note.
    page = page.replace("<p>给工程实践者的说明", "</p><p>给工程实践者的说明", 1)
    path.write_text(page.replace("</p></p>", "</p>"), encoding="utf-8")

    credit = (
        ", ".join(p["authors"]) + f' · [原文]({p["source"]}) · [CC BY 4.0]({p["license_url"]})'
        " · 中文翻译与分区影印，已调整排版。"
    )
    for file in [d / "translation/1-full-zh.md", d / "source.md"]:
        title, body = file.read_text(encoding="utf-8").split("\n", 1)
        if file.parent != d:
            body = body.replace('="assets/', '="../assets/').replace('="original.pdf', '="../original.pdf')
        file.write_text(f"{title}\n\n{credit}\n{body}", encoding="utf-8")


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[1]
    for item in json.loads((root / "papers.json").read_text(encoding="utf-8")):
        if item.get("review_id") in {"P03", "P15", "P16", "P21"}:
            rebuild(root / item["project"])
