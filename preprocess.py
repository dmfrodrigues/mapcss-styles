import base64
import mimetypes
from pathlib import Path
import posixpath
import sys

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


def preprocess(path: Path) -> str:
    environment = RelativeEnvironment(
        loader=FileSystemLoader(ROOT),
        undefined=StrictUndefined,
        autoescape=False,
        keep_trailing_newline=True,
    )
    environment.filters["data_uri"] = data_uri
    template = environment.get_template(path.resolve().relative_to(ROOT).as_posix())
    return template.render()


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <path to mapcss file>", file=sys.stderr)
        sys.exit(1)
    print(preprocess(Path(sys.argv[1])), end="")
