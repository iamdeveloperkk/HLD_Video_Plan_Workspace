"""Fragment 3 prototype: scale data reads and expose the trade-offs."""

from pathlib import Path
import sys

CODE_ROOT = Path(__file__).resolve().parents[2]
if str(CODE_ROOT) not in sys.path:
    sys.path.insert(0, str(CODE_ROOT))

from _common.engine.renderer import Renderer
from reusable.fragment_visuals import AMBER, CYAN, draw_card, draw_footer, draw_header, draw_link
from video_config import CANVAS

RENDERER = Renderer(CANVAS)


def make_frame(elapsed):
    image = RENDERER.background()
    draw_header(image, "FRAGMENT 03 / 03", "SCALE THE DATA PATH", "Caches and replicas help, but introduce consistency trade-offs.")

    draw_link(image, (250, 365), (345, 275), elapsed, 5.0)
    draw_link(image, (555, 265), (690, 265), elapsed, 8.0)
    draw_link(image, (250, 390), (690, 495), elapsed, 13.0, accent=AMBER)
    draw_link(image, (795, 440), (795, 335), elapsed, 17.0, accent=AMBER)

    draw_card(image, (55, 300, 195, 145), "APP TIER", "Many stateless instances", elapsed, 2.0)
    draw_card(image, (345, 205, 210, 130), "CACHE", "Serve repeated reads", elapsed, 5.0)
    draw_card(image, (690, 205, 210, 130), "READ REPLICA", "Serve copied data", elapsed, 9.0)
    draw_card(image, (690, 430, 210, 130), "PRIMARY DB", "Accept writes", elapsed, 13.0, AMBER)
    draw_card(image, (955, 200, 250, 135), "MORE READ CAPACITY", "Cache hits and replica reads", elapsed, 18.0)
    draw_card(image, (955, 385, 250, 145), "NEW TRADE-OFFS", "Cache invalidation and replica lag", elapsed, 22.0, AMBER)

    draw_footer(image, elapsed, "At one million users, scale measured bottlenecks, not assumptions")
    return image


def render_scene(output: Path) -> None:
    RENDERER.render(make_frame, output)