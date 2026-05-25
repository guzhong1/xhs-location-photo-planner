#!/usr/bin/env python3
"""Build a 3:4 vertical phone-readable photography guide PDF from a JSON spec."""

import argparse
import json
import textwrap
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps


DEFAULT_SIZE = (1200, 1600)
BG = (250, 248, 244)
INK = (36, 39, 43)
MUTED = (94, 99, 104)
ACCENT = (36, 93, 82)
CARD = (255, 255, 255)
NOTICE = (255, 244, 219)
SOURCE_BG = (255, 236, 232)
SOURCE_INK = (168, 48, 38)
LINE = (194, 207, 198)
DEFAULT_COPYRIGHT = "参考图仅供学习，著作权归原作者所有，如需删除请联系报告制作者。"


def font(size):
    candidates = [
        "/System/Library/Fonts/PingFang.ttc",
        "/System/Library/Fonts/STHeiti Medium.ttc",
        "/Library/Fonts/Arial Unicode.ttf",
    ]
    for path in candidates:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


FONT_TITLE = font(58)
FONT_H1 = font(46)
FONT_H2 = font(36)
FONT_BODY = font(31)
FONT_SMALL = font(24)
FONT_TINY = font(20)


def page_size(spec):
    if spec.get("page_size"):
        w, h = spec["page_size"]
        return int(w), int(h)
    return DEFAULT_SIZE


def draw_wrapped(draw, text, x, y, font_obj, fill, max_chars, line_gap=10, max_y=None):
    for raw in str(text).split("\n"):
        if not raw:
            y += font_obj.size + line_gap
            continue
        for line in textwrap.wrap(raw, width=max_chars, break_long_words=False) or [""]:
            if max_y and y > max_y:
                return y
            draw.text((x, y), line, font=font_obj, fill=fill)
            y += font_obj.size + line_gap
    return y


def load_image(root, file_name):
    img = Image.open(root / file_name).convert("RGB")
    return ImageOps.exif_transpose(img)


def copyright_notice(spec=None):
    if not spec:
        return DEFAULT_COPYRIGHT
    if spec.get("copyright_notice"):
        return str(spec["copyright_notice"])
    contact = spec.get("contact")
    if contact:
        return f"参考图仅供学习，著作权归原作者所有，如需删除请联系 {contact}。"
    return DEFAULT_COPYRIGHT


def cover_page(spec, root, size):
    w, h = size
    page = Image.new("RGB", size, BG)
    draw = ImageDraw.Draw(page)
    cover_file = spec.get("cover_file")
    if cover_file:
        img = load_image(root, cover_file)
        img.thumbnail((w, int(h * 0.58)), Image.LANCZOS)
        page.paste(img, ((w - img.width) // 2, 74))
        title_y = 120 + img.height
    else:
        title_y = 150
    if spec.get("kicker"):
        draw.rounded_rectangle((70, title_y, 380, title_y + 48), radius=16, fill=(224, 238, 230))
        draw.text((94, title_y + 10), str(spec["kicker"]), font=FONT_SMALL, fill=ACCENT)
        title_y += 78
    draw_wrapped(draw, spec.get("title", "拍摄策划"), 70, title_y, FONT_TITLE, INK, 12, 16)
    notice = spec.get(
        "reference_notice",
        "前半部分是文字攻略；后半部分有按分类整理的人像动作参考图，请继续往后翻。",
    )
    y = h - 270
    draw.rounded_rectangle((70, y, w - 70, y + 112), radius=24, fill=NOTICE, outline=(222, 176, 90), width=2)
    draw_wrapped(draw, notice, 104, y + 24, FONT_BODY, INK, 28, 9)
    return page


def text_page(title, blocks, size, footer=None):
    w, h = size
    page = Image.new("RGB", size, BG)
    draw = ImageDraw.Draw(page)
    y = 80
    y = draw_wrapped(draw, title, 70, y, FONT_H1, INK, 15, 14)
    y += 14
    draw.line((70, y, w - 70, y), fill=LINE, width=3)
    y += 38
    for block in blocks:
        if y > h - 180:
            break
        heading = block.get("heading", "")
        if heading:
            draw.text((70, y), heading, font=FONT_H2, fill=ACCENT)
            y += 46
        y = draw_wrapped(draw, block.get("body", ""), 70, y, FONT_BODY, INK, 29, 11, max_y=h - 130)
        y += 28
    if footer:
        draw.text((70, h - 70), footer, font=FONT_TINY, fill=MUTED)
    return page


def overview_page(spec, root, size):
    w, h = size
    page = Image.new("RGB", size, BG)
    draw = ImageDraw.Draw(page)
    draw.text((70, 58), spec.get("overview_title", "参考图缩略图总览"), font=FONT_H1, fill=INK)
    draw.text((70, 116), "按分类整理；后面每页一张，来源醒目标注。", font=FONT_SMALL, fill=MUTED)
    img = load_image(root, spec["overview_file"])
    img.thumbnail((w - 100, h - 230), Image.LANCZOS)
    page.paste(img, ((w - img.width) // 2, 190))
    draw.text((70, h - 70), copyright_notice(spec), font=FONT_TINY, fill=SOURCE_INK)
    return page


def category_page(category, size, spec=None):
    w, h = size
    page = Image.new("RGB", size, BG)
    draw = ImageDraw.Draw(page)
    draw.rounded_rectangle((90, 260, w - 90, h - 260), radius=34, fill=CARD, outline=LINE, width=3)
    draw.text((140, 390), "参考图分类", font=FONT_H1, fill=ACCENT)
    draw_wrapped(draw, category, 140, 488, FONT_TITLE, INK, 11, 16)
    draw_wrapped(draw, "后面每页是一张可复刻的人像动作/环境机位参考图。", 140, h - 520, FONT_BODY, MUTED, 25, 10)
    draw_wrapped(draw, copyright_notice(spec), 140, h - 430, FONT_SMALL, SOURCE_INK, 25, 8)
    return page


def image_page(item, root, size, spec=None):
    w, h = size
    page = Image.new("RGB", size, BG)
    draw = ImageDraw.Draw(page)
    draw.text((54, 46), item["title"], font=FONT_H2, fill=INK)
    source = item.get("source", "未标注")
    draw.rounded_rectangle((54, 94, min(w - 54, 680), 146), radius=18, fill=SOURCE_BG, outline=(222, 138, 126), width=2)
    draw.text((80, 106), f"图片来源：{source}", font=FONT_SMALL, fill=SOURCE_INK)
    category = item.get("category")
    if category:
        draw.rounded_rectangle((54, 158, min(w - 54, 680), 210), radius=18, fill=(224, 238, 230))
        draw.text((80, 170), str(category)[:18], font=FONT_SMALL, fill=ACCENT)
    img = load_image(root, item["file"])
    top = 240 if category else 180
    max_box = (w - 92, h - top - 260)
    img.thumbnail(max_box, Image.LANCZOS)
    x = (w - img.width) // 2
    y = top + max(0, (max_box[1] - img.height) // 2)
    page.paste(img, (x, y))
    tip = item.get("tip", "")
    if tip:
        draw.rounded_rectangle((54, h - 160, w - 54, h - 64), radius=24, fill=CARD, outline=LINE, width=2)
        draw_wrapped(draw, tip, 82, h - 136, FONT_SMALL, INK, 31, 8)
    draw.text((70, h - 42), copyright_notice(spec), font=FONT_TINY, fill=SOURCE_INK)
    return page


def source_page(spec, size):
    notice = copyright_notice(spec)
    note = spec.get("source_note") or notice
    if notice not in note:
        note = f"{note}\n{notice}"
    return text_page("来源和版权", [{"heading": "说明", "body": note}], size)


def save_page_images(pages, out_dir):
    out_dir.mkdir(parents=True, exist_ok=True)
    for old in out_dir.glob("*.jpg"):
        old.unlink()
    for i, page in enumerate(pages, 1):
        page.save(out_dir / f"{i:02d}.jpg", quality=92)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("spec")
    parser.add_argument("--out", required=True)
    parser.add_argument("--page-images-dir", default=None)
    args = parser.parse_args()

    spec_path = Path(args.spec)
    root = spec_path.parent
    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    size = page_size(spec)

    pages = [cover_page(spec, root, size)]
    for page_spec in spec.get("text_pages", []):
        pages.append(text_page(page_spec["title"], page_spec.get("blocks", []), size))

    if spec.get("overview_file"):
        pages.append(overview_page(spec, root, size))

    last_category = None
    for item in spec.get("image_items", []):
        category = item.get("category")
        if category and category != last_category:
            pages.append(category_page(category, size, spec))
            last_category = category
        pages.append(image_page(item, root, size, spec))

    pages.append(source_page(spec, size))

    if not pages:
        raise SystemExit("No pages generated from spec")
    out = Path(args.out)
    pages[0].save(out, save_all=True, append_images=pages[1:], resolution=144)
    page_images_dir = Path(args.page_images_dir) if args.page_images_dir else out.parent / "PDF逐页图片"
    save_page_images(pages, page_images_dir)
    print(out)
    print(page_images_dir)


if __name__ == "__main__":
    main()
