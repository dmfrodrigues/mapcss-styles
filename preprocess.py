import base64
import math
import mimetypes
from pathlib import Path
import posixpath
import re
import sys
import xml.etree.ElementTree as ET

from jinja2 import Environment, FileSystemLoader, StrictUndefined, pass_context
from jinja2.runtime import Context


ROOT = Path(__file__).resolve().parent


class RelativeEnvironment(Environment):
    def join_path(self, template: str, parent: str) -> str:
        return posixpath.normpath(posixpath.join(posixpath.dirname(parent), template))


@pass_context
def data_uri(context: Context, filename: str) -> str:
    if context.name is None:
        raise ValueError("Cannot resolve an image path without a template name")
    path = ROOT / Path(context.name).parent / filename
    media_type, encoding = mimetypes.guess_type(str(path))
    if encoding is not None:
        raise ValueError(f"Encoded image files are not supported: {path}")
    if media_type is None:
        raise ValueError(f"Cannot determine media type for image: {path}")
    content = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:{media_type};base64,{content}"


def replace_svg_color(uri: str, old_color: str, new_color: str) -> str:
    prefix = "data:image/svg+xml;base64,"
    if not uri.startswith(prefix):
        raise ValueError("Expected a base64-encoded SVG data URI")
    content = base64.b64decode(uri[len(prefix):], validate=True)
    old = old_color.encode("ascii")
    if not old or old not in content:
        raise ValueError(f"SVG does not contain color {old_color!r}")
    content = content.replace(old, new_color.encode("ascii"))
    return prefix + base64.b64encode(content).decode("ascii")


def rotate_svg(uri: str, degrees: int) -> str:
    if degrees not in (0, 90, 180, 270):
        raise ValueError(f"Unsupported SVG rotation: {degrees}")
    prefix = "data:image/svg+xml;base64,"
    if not uri.startswith(prefix):
        raise ValueError("Expected a base64-encoded SVG data URI")
    root = ET.fromstring(base64.b64decode(uri[len(prefix):], validate=True))
    if root.tag != "{http://www.w3.org/2000/svg}svg":
        raise ValueError("Expected an SVG document")
    viewbox = root.get("viewBox")
    if viewbox is None:
        raise ValueError("SVG must have a viewBox")
    values = [float(value) for value in re.split(r"[\s,]+", viewbox.strip())]
    if len(values) != 4 or not all(math.isfinite(value) for value in values) or values[2] <= 0 or values[3] <= 0:
        raise ValueError(f"Invalid SVG viewBox: {viewbox}")
    x, y, width, height = values
    center_x, center_y = x + width / 2, y + height / 2
    if not math.isfinite(center_x) or not math.isfinite(center_y):
        raise ValueError(f"Invalid SVG viewBox: {viewbox}")
    if degrees in (90, 270):
        root.set("viewBox", f"{center_x - height / 2} {center_y - width / 2} {height} {width}")
        old_width, old_height = root.get("width"), root.get("height")
        for name, value in (("width", old_height), ("height", old_width)):
            if value is None:
                root.attrib.pop(name, None)
            else:
                root.set(name, value)
    group = ET.Element("{http://www.w3.org/2000/svg}g", {
        "transform": f"rotate({degrees} {center_x} {center_y})"
    })
    group.extend(root)
    root[:] = [group]
    content = base64.b64encode(ET.tostring(root, encoding="utf-8")).decode("ascii")
    return prefix + content


def preprocess(path: Path) -> str:
    environment = RelativeEnvironment(
        loader=FileSystemLoader(ROOT),
        undefined=StrictUndefined,
        autoescape=False,
        keep_trailing_newline=True,
    )
    environment.filters["data_uri"] = data_uri
    environment.filters["replace_svg_color"] = replace_svg_color
    environment.filters["rotate_svg"] = rotate_svg
    template = environment.get_template(path.resolve().relative_to(ROOT).as_posix())
    return template.render()


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <path to mapcss file>", file=sys.stderr)
        sys.exit(1)
    print(preprocess(Path(sys.argv[1])), end="")
