"""Fragment 2 prototype: distribute requests across application servers."""

from pathlib import Path
import sys

CODE_ROOT = Path(__file__).resolve().parents[2]
if str(CODE_ROOT) not in sys.path:
    sys.path.insert(0, str(CODE_ROOT))

from _common.engine.renderer import Renderer
from reusable.fragment_visuals import AMBER, draw_card, draw_footer, draw_header, draw_link
from video_config import CANVAS

RENDERER = Renderer(CANVAS)


def make_frame(elapsed):
    image = RENDERER.background()
    draw_header(image, "FRAGMENT 02 / 03", "SPREAD THE WORK", "A load balancer distributes requests across stateless app instances.")

    draw_link(image, (300, 370), (440, 255), elapsed, 5.0)
    draw_link(image, (300, 370), (440, 395), elapsed, 5.5)
    draw_link(image, (300, 370), (440, 535), elapsed, 6.0)
    draw_link(image, (665, 255), (850, 375), elapsed, 11.0, width=3)
    draw_link(image, (665, 395), (850, 375), elapsed, 11.5, width=3)
    draw_link(image, (665, 535), (850, 375), elapsed, 12.0, width=3)

    draw_card(image, (70, 300, 230, 140), "LOAD BALANCER", "Routes each incoming request", elapsed, 3.0)
    draw_card(image, (440, 205, 225, 100), "APP SERVER A", "Stateless instance", elapsed, 5.0)
    draw_card(image, (440, 345, 225, 100), "APP SERVER B", "Stateless instance", elapsed, 7.0)
    draw_card(image, (440, 485, 225, 100), "APP SERVER C", "Add capacity horizontally", elapsed, 9.0)
    draw_card(image, (850, 300, 250, 150), "SHARED DATABASE", "Still a possible bottleneck", elapsed, 12.0, AMBER)
    draw_card(image, (220, 475, 190, 88), "1 INSTANCE", "Scale out to N", elapsed, 19.0)

    draw_footer(image, elapsed, "Scale the stateless application tier; watch the shared data tier")
    return image


def render_scene(output: Path) -> None:
    RENDERER.render(make_frame, output)