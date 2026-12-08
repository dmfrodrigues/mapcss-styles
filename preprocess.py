import base64
import mimetypes
import re
from pathlib import Path

currentDirectory = None

def replaceIconImage(match: re.Match[str]) -> str:
    global currentDirectory

    imagePath = currentDirectory / match.group(1)
    mediaType, encoding = mimetypes.guess_type(str(imagePath))
    if encoding is not None:
        raise ValueError(f"Encoded image files are not supported: {imagePath}")
    if mediaType is None:
        raise ValueError(f"Cannot determine media type for image: {imagePath}")
    imageContent = base64.b64encode(imagePath.read_bytes()).decode("ascii")
    return f'icon-image: "data:{mediaType};base64,{imageContent}"'

def importFile(match: re.Match[str]) -> str:
    global currentDirectory

    relativePath = match.group(1)
    importPath = currentDirectory / relativePath
    importContent = preprocess(importPath)
    
    return f"/* import {relativePath} */\n{importContent}\n/* endimport {relativePath} */"

def preprocess(path: Path) -> str:
    global currentDirectory
    currentDirectory = path.resolve().parent
    with open(path, "r", encoding="utf-8") as f:
        content = f.read()
    content = re.sub(
        r'icon-image:\s*"((?![a-zA-Z][a-zA-Z0-9+.-]*:)[^"\r\n]+)"',
        replaceIconImage,
        content,
    )
    content = re.sub(
        r'@import\s+"((?![a-zA-Z][a-zA-Z0-9+.-]*:)[^"\r\n]+)";',
        importFile,
        content
    )
    return content

if __name__ == "__main__":
    import sys
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <path to mapcss file>")
        sys.exit(1)
    path = Path(sys.argv[1])
    content = preprocess(path)
    print(content)
