"""Shared drawing helpers for the draft scaling fragments."""

import math

from PIL import ImageDraw

from _common.engine.canvas import BLUE, MUTED, PANEL, WHITE
from _common.engine.typography import centered_text, font

CYAN = (69, 210, 205)
AMBER = (245, 178, 72)
RED = (239, 94, 91)


def alpha(rgb, opacity):
    return (*rgb, int(max(0.0, min(1.0, opacity)) * 255))


def reveal(elapsed, start, duration=0.7):
    progress = max(0.0, min(1.0, (elapsed - start) / duration))
    return progress * progress * (3.0 - 2.0 * progress)


def draw_header(image, fragment, title, subtitle):
    draw = ImageDraw.Draw(image)
    draw.text((52, 30), title, font=font(27, True), fill=WHITE)
    draw.text((54, 70), subtitle, font=font(15), fill=MUTED)
    draw.rounded_rectangle((1050, 30, 1228, 67), radius=8, fill=(*PANEL, 255), outline=(*BLUE, 220), width=1)
    centered_text(draw, (1057, 34, 1221, 63), fragment.upper(), font(12, True), CYAN)


def draw_card(image, bounds, title, subtitle, elapsed, start=0.0, accent=BLUE):
    opacity = reveal(elapsed, start)
    if opacity <= 0:
        return
    x, y, width, height = bounds
    draw = ImageDraw.Draw(image)
    draw.rounded_rectangle(
        (x, y, x + width, y + height),
        radius=12,
        fill=(*PANEL, int(245 * opacity)),
        outline=alpha(accent, opacity),
        width=2,
    )
    if subtitle:
        title_box = (x + 10, y + 12, x + width - 10, y + height * 0.58)
        subtitle_box = (x + 12, y + height * 0.58, x + width - 12, y + height - 9)
        centered_text(draw, title_box, title, font(16, True), alpha(WHITE, opacity))
        centered_text(draw, subtitle_box, subtitle, font(12), alpha(MUTED, opacity))
    else:
        centered_text(draw, (x + 10, y + 8, x + width - 10, y + height - 8), title, font(16, True), alpha(WHITE, opacity))


def draw_link(image, start, end, elapsed, reveal_at, accent=CYAN, width=4):
    opacity = reveal(elapsed, reveal_at, 0.45)
    if opacity <= 0:
        return
    draw = ImageDraw.Draw(image)
    x1, y1 = start
    x2, y2 = end
    draw.line((x1, y1, x2, y2), fill=alpha(accent, opacity), width=width)
    angle = math.atan2(y2 - y1, x2 - x1)
    tip_length = 12
    tip = [
        (x2, y2),
        (x2 - tip_length * math.cos(angle - 0.48), y2 - tip_length * math.sin(angle - 0.48)),
        (x2 - tip_length * math.cos(angle + 0.48), y2 - tip_length * math.sin(angle + 0.48)),
    ]
    draw.polygon(tip, fill=alpha(accent, opacity))
    packet_progress = ((elapsed - reveal_at) / 2.8) % 1.0
    packet_x = x1 + (x2 - x1) * packet_progress
    packet_y = y1 + (y2 - y1) * packet_progress
    draw.ellipse((packet_x - 5, packet_y - 5, packet_x + 5, packet_y + 5), fill=alpha(WHITE, opacity))


def draw_footer(image, elapsed, takeaway):
    draw = ImageDraw.Draw(image)
    centered_text(draw, (58, 612, 1222, 654), takeaway, font(16, True), WHITE)
    draw.rounded_rectangle((54, 680, 1226, 688), radius=4, fill=(*PANEL, 255))
    progress = max(0.0, min(1.0, elapsed / 30.0))
    draw.rounded_rectangle((54, 680, 54 + 1172 * progress, 688), radius=4, fill=CYAN)