import base64
import fileinput
import mimetypes
import re
from pathlib import Path


def replaceIconImage(match: re.Match[str], currentDirectory: Path) -> str:
    imagePath = currentDirectory / match.group(1)
    mediaType, encoding = mimetypes.guess_type(str(imagePath))
    if encoding is not None:
        raise ValueError(f"Encoded image files are not supported: {imagePath}")
    if mediaType is None:
        raise ValueError(f"Cannot determine media type for image: {imagePath}")
    imageContent = base64.b64encode(imagePath.read_bytes()).decode("ascii")
    return f'icon-image: "data:{mediaType};base64,{imageContent}"'


for line in fileinput.input():
    currentDirectory = Path.cwd() if fileinput.isstdin() else Path(fileinput.filename()).resolve().parent
    print(
        re.sub(
            r'icon-image:\s*"((?![a-zA-Z][a-zA-Z0-9+.-]*:)[^"\r\n]+)"',
            lambda match: replaceIconImage(match, currentDirectory),
            line,
        ),
        end="",
    )
