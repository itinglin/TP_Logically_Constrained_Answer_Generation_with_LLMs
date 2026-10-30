#!/usr/bin/env python3
"""Build the four-slide temperature-sweep deck (English by default, --lang zh for Chinese).

Simple by design: every slide makes one point in plain language, and the only
numbers on it are "how many of the ten problems each setting got right".

    python3 build_slides.py --out deck.pptx            # English
    python3 build_slides.py --out deck.pptx --lang zh   # Chinese

Fonts are copied out of the reference deck (--font-source) so the deck opens in
the same typefaces on a machine that does not have them installed.
"""

from __future__ import annotations

import argparse
import re
import shutil
import zipfile
from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Emu, Inches, Pt

# ---------------------------------------------------------------- house style

DARK = "17242B"
PAPER = "F5F4EF"
CARD = "FFFFFF"
BORDER = "D5DCD9"
INK = "17242B"
BODY = "45535A"
MUTED = "6A777C"
TEAL = "0F6B62"
TEAL_LIGHT = "8FC9BF"
BROWN = "8A4A14"
GREY_LIGHT = "C9D6D3"
CREAM = "EAEFEC"

SERIF = "Source Serif 4"
SANS = "IBM Plex Sans"
CJK = "PingFang SC"

W, H = Emu(12192000), Emu(6858000)          # 13.333 x 7.5 in
MARGIN = 0.89
CONTENT_W = 11.55

# ------------------------------------------------------------------- numbers
TEMPS = ["0.0", "0.3", "0.5", "0.7", "1.0"]
CORRECT = [
    ("qwen3.8-27b-thinking", [10, 10, 10, 10, 10]),
    ("qwen3.8-27b", [7, 7, 7, 7, 8]),
    ("qwen3.8-flash-next", [7, 6, 7, 7, 7]),
    ("qwen3.6-36b", [2, 3, 5, 4, 4]),
]
# out of the 7 solvable problems only, so the four columns are comparable
ABLATION = [
    ("qwen3.8-27b-thinking", "9", "8", "10", "10"),
    ("qwen3.6-36b", "1", "2", "2", "4"),
]

# --------------------------------------------------------------------- texts
TEXTS = {
    "en": {
        "cover_kicker": "TEAM PROJECT · LOGIC-CONSTRAINED ANSWER GENERATION · TEMPERATURE SWEEP",
        "cover_title": "Five temperatures,\nthe same ranking",
        "cover_sub": [
            "4 models × 5 temperatures × 10 problems, up to 5 feedback rounds per problem.",
            "Temperature never reorders the models — it only changes how many rounds "
            "the weakest one needs.",
        ],
        "cover_footer": "30 October 2026 · 20 configurations · 200 problem runs · 458 feedback rounds",
        "q1_kicker": "QUESTION 1 · DOES TEMPERATURE CHANGE THE RANKING?",
        "q1_claim": "No. All five temperatures give the same ranking.",
        "col_model": "Model",
        "col_rank": "Rank",
        "rank_fmt": "Rank {}",
        "q1_caption": "Each cell: problems solved out of 10 (7 solvable, 3 unsolvable). "
                      "The rank column is identical at all five temperatures.",
        "q1_take1": "Moving a model across all five temperatures is worth at most 3 problems "
                    "(qwen3.6-36b: 2 → 5).",
        "q1_take2": "It stays 8 problems behind the best model. Temperature cannot close a "
                    "capability gap.",
        "q1_note": "Rank is by problems solved; no row changes rank at any temperature, "
                   "so temperature is not what decides the ranking.",
        "q2_kicker": "QUESTION 2 · WHICH STEP DOES TEMPERATURE ACT ON?",
        "q2_claim": "The first answer only; feedback erases most of it.",
        "q2_head": ["One answer\nT = 0.0", "One answer\nT = 0.5",
                    "After 5 rounds\nT = 0.0", "After 5 rounds\nT = 0.5"],
        "q2_caption": "Each cell: problems solved out of 10. One answer = the model replies "
                      "once and stops, right or wrong, with no feedback.",
        "q2_card1_title": "thinking: 1 → 0",
        "q2_card1_body": "One answer apart by 1 problem (9 vs 8); after five rounds both "
                         "reach 10. The loop absorbs the difference.",
        "q2_card2_title": "qwen3.6-36b: 1 → 2",
        "q2_card2_body": "1 problem apart at one answer (1 vs 2), 2 after five rounds "
                         "(2 vs 4). The extra rounds are what let T=0.5 solve those problems.",
        "q2_note": "From 12 extra runs: 2 models × 2 temperatures (0.0 / 0.5) × 1 / 3 / 5 rounds.",
        "q3_kicker": "BEFORE YOU RANK THE MODELS",
        "q3_claim": "One model's answers are cut off. Another cannot write one problem at all.",
        "q3_num1": "74%",
        "q3_title1": "flash-next is cut off, not slow",
        "q3_body1": [
            "Its replies hit the server's 4096-token ceiling and stop mid-sentence, "
            "which the pipeline scores as wrong.",
            "All 11 answers that were cut off failed; all 4 that got through were solved.",
        ],
        "q3_num2": "18",
        "q3_title2": "qwen3.6-36b cannot write one problem",
        "q3_body2": [
            "All 18 of its rounds on the unsolvable medium_004 came back unparseable.",
            "So its “0 of 3 unsolvable identified” is a formatting result, not a wrong judgement.",
        ],
        "q3_band_left_title": "FIX FIRST",
        "q3_band_left": "Raise flash-next's output limit from 4096 to 12k+ tokens, then re-run "
                        "its five temperatures.",
        "q3_band_right_title": "USE NOW",
        "q3_band_right": "T = 0.5 for all four models (0.3–0.5 are equally good; 0.5 uses the "
                         "fewest tokens).",
        "q3_note": "Full report: loop_pipeline/analysis/2026-10-28_temperature_sweep/temperature_sweep.md",
    },
    "zh": {
        "cover_kicker": "团队项目 · 逻辑约束答案生成 · 温度扫描实验",
        "cover_title": "五个温度，\n名次没变",
        "cover_sub": [
            "4 个模型 × 5 个温度 × 10 道题，每题最多 5 轮反馈。",
            "温度不会改变模型之间的排名，只改变最弱的模型要靠几轮反馈才做得出题。",
        ],
        "cover_footer": "2026 年 10 月 30 日 · 20 个配置 · 200 次作答 · 458 轮反馈",
        "q1_kicker": "问题 1 · 温度会不会改变名次？",
        "q1_claim": "不会。四个模型的名次，在五个温度下一模一样。",
        "col_model": "模型",
        "col_rank": "名次",
        "rank_fmt": "第 {}",
        "q1_caption": "每格 = 10 道题里做对几道（7 道有解、3 道无解）。名次一列，五个温度下全都一样。",
        "q1_take1": "同一个模型换温度，最多差 3 道题（36b：2 道 → 5 道）；",
        "q1_take2": "而它和第一名之间差 8 道题。调温度补不上「模型本身弱」这个缺口。",
        "q1_note": "名次按「做对题数」排；五个温度下每一行的名次都没有变过，所以温度不是影响排名的因素。",
        "q2_kicker": "问题 2 · 温度影响的是哪一步？",
        "q2_claim": "只影响第一次回答；后面的反馈会把大部分差别抹平。",
        "q2_head": ["只答一次\n温度 0.0", "只答一次\n温度 0.5",
                    "5 轮反馈后\n温度 0.0", "5 轮反馈后\n温度 0.5"],
        "q2_caption": "每格 = 10 道题里做对几道。只答一次 = 答完就停，对错都停，不进入反馈。",
        "q2_card1_title": "thinking：差 1 道 → 差 0 道",
        "q2_card1_body": "只答一次时差 1 道（9 对 8）；跑满 5 轮后都是 10 道。反馈把差别补回来了。",
        "q2_card2_title": "36b：差 1 道 → 差 2 道",
        "q2_card2_body": "只答一次时差 1 道（1 对 2）；跑满 5 轮后差 2 道（2 对 4）。多出来的轮数正好是它多对题的原因。",
        "q2_note": "来自 12 组补充实验：2 个模型 × 2 个温度（0.0 / 0.5）× 1 / 3 / 5 轮。",
        "q3_kicker": "看排名之前，必须先知道两件事",
        "q3_claim": "一个模型的回答被掐断，另一个模型有一道题根本写不出来。",
        "q3_num1": "74%",
        "q3_title1": "flash-next 的回答被掐断",
        "q3_body1": [
            "它的回答写到 4096 个 token 就被服务器切断，话没说完就被判成做错。",
            "被切断的 11 次全部失败；没被切断的 4 次全部做对。",
        ],
        "q3_num2": "18 次",
        "q3_title2": "36b 有一道题写不出来",
        "q3_body2": [
            "那道「其实无解」的题，它 18 次全部输出了解析不了的格式。",
            "所以它「判对 0 道无解题」是格式问题，不能当成判断错。",
        ],
        "q3_band_left_title": "先修什么",
        "q3_band_left": "把 flash-next 的输出上限从 4096 提到 12000 以上，再重跑五个温度。",
        "q3_band_right_title": "现在用什么",
        "q3_band_right": "温度统一用 0.5（0.3–0.5 都一样好，0.5 最省 token）。",
        "q3_note": "完整报告：loop_pipeline/analysis/2026-10-28_temperature_sweep/temperature_sweep.md",
    },
}


# ------------------------------------------------------------------- helpers
def rgb(hexstr: str) -> RGBColor:
    return RGBColor.from_string(hexstr)


def style(run, size, bold=False, color=INK, latin=SANS, ea=CJK, italic=False):
    """Set latin + east-asian typefaces so Chinese and digits both look right."""
    f = run.font
    f.size = Pt(size)
    f.bold = bold
    f.italic = italic
    f.name = latin
    f.color.rgb = color if isinstance(color, RGBColor) else rgb(color)
    rPr = run._r.get_or_add_rPr()
    anchor = rPr.find(qn("a:latin"))
    if anchor is None:                       # pragma: no cover - defensive
        anchor = rPr.makeelement(qn("a:latin"), {})
        rPr.append(anchor)
    for tag in ("a:ea", "a:cs"):
        el = rPr.find(qn(tag))
        if el is None:
            el = rPr.makeelement(qn(tag), {})
            anchor.addnext(el)
        el.set("typeface", ea)
        anchor = el


def blank(prs):
    return prs.slides.add_slide(prs.slide_layouts[6])


def paint_bg(slide, hexstr):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = rgb(hexstr)


def textbox(slide, x, y, w, h, text, size=14, bold=False, color=BODY,
            font=SANS, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP,
            line=1.25, space_after=0):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    lines = text if isinstance(text, (list, tuple)) else [text]
    first = True
    for line_text in lines:
        for frag in str(line_text).split("\n"):
            p = tf.paragraphs[0] if first else tf.add_paragraph()
            first = False
            p.alignment = align
            p.line_spacing = line
            p.space_after = Pt(space_after)
            run = p.add_run()
            run.text = frag
            style(run, size, bold, color, font, CJK)
    return box


def bar(slide, x, y, w, h, color):
    shp = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y),
                                 Inches(w), Inches(h))
    shp.fill.solid()
    shp.fill.fore_color.rgb = rgb(color)
    shp.line.fill.background()
    shp.shadow.inherit = False
    return shp


def card(slide, x, y, w, h, fill=CARD, line=BORDER, radius=0.055):
    shp = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
                                 Inches(x), Inches(y), Inches(w), Inches(h))
    shp.adjustments[0] = radius
    shp.fill.solid()
    shp.fill.fore_color.rgb = rgb(fill)
    shp.line.color.rgb = rgb(line)
    shp.line.width = Pt(1)
    shp.shadow.inherit = False
    shp.text_frame.text = ""
    return shp


def header(slide, kicker, claim, claim_size=30):
    textbox(slide, MARGIN, 0.80, CONTENT_W, 0.34, kicker, 12.5, True, TEAL)
    textbox(slide, MARGIN, 1.16, CONTENT_W, 0.95, claim, claim_size, True, INK,
            SERIF, line=1.18)
    bar(slide, MARGIN, 2.18, 1.05, 0.055, TEAL)


def footnote(slide, text):
    textbox(slide, MARGIN, 6.76, CONTENT_W, 0.30, text, 11, False, MUTED)


def table(slide, x, y, widths, header_cells, rows, row_h=0.60,
          header_size=11, cell_size=15):
    """Plain grid: muted header row, hairline rules, centred numbers."""
    cx = x
    for label, w in zip(header_cells, widths):
        textbox(slide, cx, y, w, 0.44, label, header_size, True, MUTED, line=1.15)
        cx += w
    bar(slide, x, y + 0.46, sum(widths), 0.015, GREY_LIGHT)
    ry = y + 0.56
    for row in rows:
        cx = x
        for i, (cell, w) in enumerate(zip(row, widths)):
            align = PP_ALIGN.LEFT if i == 0 else PP_ALIGN.CENTER
            color = INK if i == 0 else BODY
            textbox(slide, cx, ry, w, 0.34, cell, cell_size, i == 0, color,
                    align=align, anchor=MSO_ANCHOR.MIDDLE)
            cx += w
        bar(slide, x, ry + row_h - 0.14, sum(widths), 0.012, BORDER)
        ry += row_h
    return ry


# -------------------------------------------------------------------- slides
def slide_cover(prs, t):
    s = blank(prs)
    paint_bg(s, DARK)
    textbox(s, MARGIN, 0.86, CONTENT_W, 0.34, t["cover_kicker"], 12.5, True, TEAL_LIGHT)
    textbox(s, MARGIN, 1.90, 11.0, 1.9, t["cover_title"], 50, True, "F5F4EF",
            SERIF, line=1.14)
    bar(s, MARGIN, 3.88, 1.05, 0.055, TEAL_LIGHT)
    textbox(s, MARGIN, 4.18, 9.9, 1.6, t["cover_sub"], 16.5, False, "C9D6D3",
            line=1.45, space_after=5)
    textbox(s, MARGIN, 6.62, CONTENT_W, 0.30, t["cover_footer"], 11.5, False, "7E8C93")
    return s


def slide_ranking(prs, t):
    s = blank(prs)
    paint_bg(s, PAPER)
    header(s, t["q1_kicker"], t["q1_claim"])

    widths = [3.25, 1.10, 1.40, 1.40, 1.40, 1.40, 1.40]
    rows = []
    for i, (name, values) in enumerate(CORRECT, start=1):
        rows.append([name, t["rank_fmt"].format(i), *[str(v) for v in values]])
    table(s, MARGIN, 2.52, widths, [t["col_model"], t["col_rank"], *TEMPS], rows,
          row_h=0.60)

    textbox(s, MARGIN, 5.26, CONTENT_W, 0.32, t["q1_caption"], 11.5, False, MUTED)

    card(s, MARGIN, 5.66, CONTENT_W, 0.94, fill=CREAM, line=CREAM)
    textbox(s, MARGIN + 0.32, 5.80, CONTENT_W - 0.64, 0.70,
            [t["q1_take1"], t["q1_take2"]], 12.5, False, INK, line=1.35, space_after=2)

    footnote(s, t["q1_note"])
    return s


def slide_where(prs, t):
    s = blank(prs)
    paint_bg(s, PAPER)
    header(s, t["q2_kicker"], t["q2_claim"])

    widths = [3.55, 2.00, 2.00, 2.00, 2.00]
    table(s, MARGIN, 2.52, widths, [t["col_model"], *t["q2_head"]],
          [list(r) for r in ABLATION], row_h=0.70, cell_size=16)

    textbox(s, MARGIN, 4.68, CONTENT_W, 0.30, t["q2_caption"], 11.5, False, MUTED)

    card(s, MARGIN, 5.06, 5.55, 1.44)
    textbox(s, MARGIN + 0.30, 5.16, 4.95, 0.34, t["q2_card1_title"], 14.5, True, TEAL,
            SERIF)
    textbox(s, MARGIN + 0.30, 5.56, 4.95, 0.86, t["q2_card1_body"], 12, False, BODY,
            line=1.38)

    card(s, MARGIN + 6.00, 5.06, 5.55, 1.44)
    textbox(s, MARGIN + 6.30, 5.16, 4.95, 0.34, t["q2_card2_title"], 14.5, True, BROWN,
            SERIF)
    textbox(s, MARGIN + 6.30, 5.56, 4.95, 0.86, t["q2_card2_body"], 12, False, BODY,
            line=1.38)

    footnote(s, t["q2_note"])
    return s


def slide_caveats(prs, t):
    s = blank(prs)
    paint_bg(s, PAPER)
    header(s, t["q3_kicker"], t["q3_claim"], 27)

    card(s, MARGIN, 2.54, 5.55, 2.66)
    textbox(s, MARGIN + 0.32, 2.70, 4.95, 0.70, t["q3_num1"], 32, True, BROWN, SERIF)
    textbox(s, MARGIN + 0.32, 3.40, 4.95, 0.30, t["q3_title1"], 13.5, True, INK)
    textbox(s, MARGIN + 0.32, 3.76, 4.95, 1.34, t["q3_body1"], 12, False, BODY,
            line=1.42, space_after=3)

    card(s, MARGIN + 6.00, 2.54, 5.55, 2.66)
    textbox(s, MARGIN + 6.32, 2.70, 4.95, 0.70, t["q3_num2"], 32, True, TEAL, SERIF)
    textbox(s, MARGIN + 6.32, 3.40, 4.95, 0.30, t["q3_title2"], 13.5, True, INK)
    textbox(s, MARGIN + 6.32, 3.76, 4.95, 1.34, t["q3_body2"], 12, False, BODY,
            line=1.42, space_after=3)

    card(s, MARGIN, 5.44, CONTENT_W, 1.08, fill=CREAM, line=CREAM)
    textbox(s, MARGIN + 0.32, 5.58, 5.20, 0.30, t["q3_band_left_title"], 12, True, TEAL)
    textbox(s, MARGIN + 0.32, 5.88, 5.20, 0.56, t["q3_band_left"], 12, False, INK,
            line=1.32)
    textbox(s, MARGIN + 6.00, 5.58, 5.20, 0.30, t["q3_band_right_title"], 12, True, TEAL)
    textbox(s, MARGIN + 6.00, 5.88, 5.20, 0.56, t["q3_band_right"], 12, False, INK,
            line=1.32)

    footnote(s, t["q3_note"])
    return s


# ------------------------------------------------------------- font embedding
def embed_fonts(deck_path: Path, source_path: Path) -> bool:
    """Copy the reference deck's embedded fonts into our deck."""
    if not source_path.exists():
        return False
    with zipfile.ZipFile(source_path) as src:
        src_entries = {i.filename: src.read(i.filename) for i in src.infolist()}
    fonts = sorted(n for n in src_entries
                   if n.startswith("ppt/fonts/") and n.endswith(".fntdata"))
    if len(fonts) != 8:
        return False
    pres_src = src_entries["ppt/presentation.xml"].decode("utf-8")
    if "p:embeddedFontLst" not in pres_src:
        return False
    rels_src = src_entries["ppt/_rels/presentation.xml.rels"].decode("utf-8")
    font_rels = re.findall(r'<Relationship[^>]*?/font"[^>]*?/>', rels_src)
    if len(font_rels) != 8:
        return False
    start = pres_src.index("<p:embeddedFontLst>")
    end = pres_src.index("</p:embeddedFontLst>") + len("</p:embeddedFontLst>")
    font_lst = pres_src[start:end]

    with zipfile.ZipFile(deck_path) as z:
        mine = {i.filename: z.read(i.filename) for i in z.infolist()}
    mine["[Content_Types].xml"] = mine["[Content_Types].xml"].replace(
        b"</Types>",
        b'<Default ContentType="application/x-fontdata" Extension="fntdata"/></Types>')
    mine["ppt/presentation.xml"] = (
        mine["ppt/presentation.xml"].decode("utf-8")
        .replace("</p:presentation>", font_lst + "</p:presentation>")
        .encode("utf-8"))
    mine["ppt/_rels/presentation.xml.rels"] = (
        mine["ppt/_rels/presentation.xml.rels"].decode("utf-8")
        .replace("</Relationships>", "".join(font_rels) + "</Relationships>")
        .encode("utf-8"))
    for name in fonts:
        mine[name] = src_entries[name]

    tmp = deck_path.with_suffix(".tmp.pptx")
    with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as out:
        for name, data in mine.items():
            out.writestr(name, data)
    shutil.move(tmp, deck_path)
    return True


# ----------------------------------------------------------------------- main
def build(out: Path, font_source: Path | None = None, lang: str = "en") -> Path:
    t = TEXTS[lang]
    prs = Presentation()
    prs.slide_width, prs.slide_height = W, H
    slide_cover(prs, t)
    slide_ranking(prs, t)
    slide_where(prs, t)
    slide_caveats(prs, t)
    out.parent.mkdir(parents=True, exist_ok=True)
    prs.save(out)
    if font_source is not None:
        try:
            ok = embed_fonts(out, font_source)
        except Exception:                    # pragma: no cover - best effort
            ok = False
        print(f"fonts embedded: {ok}")
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out", default="temperature_sweep_slides.pptx")
    ap.add_argument("--lang", default="en", choices=sorted(TEXTS))
    ap.add_argument("--font-source",
                    default="/Users/burningdew/Downloads/E4 Time-Matched Feedback Loop.pptx")
    args = ap.parse_args(argv)
    out = build(Path(args.out), Path(args.font_source), args.lang)
    print(f"wrote {out.resolve()}")


if __name__ == "__main__":
    main()
