"""Fragment 1 prototype: the single-server starting point."""

from pathlib import Path
import sys

CODE_ROOT = Path(__file__).resolve().parents[2]
if str(CODE_ROOT) not in sys.path:
    sys.path.insert(0, str(CODE_ROOT))

from _common.engine.renderer import Renderer
from reusable.fragment_visuals import AMBER, RED, draw_card, draw_footer, draw_header, draw_link
from video_config import CANVAS

RENDERER = Renderer(CANVAS)


def make_frame(elapsed):
    image = RENDERER.background()
    draw_header(image, "FRAGMENT 01 / 03", "START WITH ONE USER", "One request path keeps the first version easy to understand.")

    draw_link(image, (280, 330), (440, 330), elapsed, 4.0)
    draw_link(image, (710, 330), (870, 330), elapsed, 7.0)
    draw_card(image, (70, 255, 210, 150), "ONE USER", "Requests enter the system", elapsed, 0.8)
    draw_card(image, (440, 230, 270, 200), "APPLICATION", "One server runs the logic", elapsed, 3.0)
    draw_card(image, (870, 255, 240, 150), "DATABASE", "The system stores state", elapsed, 6.0)
    draw_card(image, (130, 465, 390, 100), "Traffic grows", "More requests share the same capacity", elapsed, 14.0, AMBER)
    draw_card(image, (620, 465, 460, 100), "Find the first bottleneck", "Measure before adding complexity", elapsed, 21.0, RED)

    draw_footer(image, elapsed, "Baseline: one application server and one database")
    return image


def render_scene(output: Path) -> None:
    RENDERER.render(make_frame, output)