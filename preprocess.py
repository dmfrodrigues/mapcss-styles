import base64
import mimetypes
import re
from pathlib import Path
import sys

macros = {}

def defineMacro(match: re.Match[str]) -> str:
    global macros
    
    name = match.group(1)
    params = [param.strip() for param in match.group(2).split(",") if param.strip()]
    body = match.group(3)
    for paramIndex, paramName in enumerate(params):
        body = re.sub(rf'(\W){paramName}(\W)', rf'\1{{{paramIndex}}}\2', body)
    
    macros[name] = body
    
    return ""

def parseMacroArgs(content: str, start: int, name: str) -> tuple[list[str], int]:
    args = []
    argStart = start
    depth = 1
    quote = None
    escaped = False
    for index in range(start, len(content)):
        char = content[index]
        if quote is not None:
            if escaped:
                escaped = False
            elif char == "\\":
                escaped = True
            elif char == quote:
                quote = None
        elif char in "\"'":
            quote = char
        elif char == "(":
            depth += 1
        elif char == ")":
            depth -= 1
            if depth == 0:
                args.append(content[argStart:index].strip())
                return args, index + 1
        elif char == "," and depth == 1:
            args.append(content[argStart:index].strip())
            argStart = index + 1
    raise ValueError(f"Unclosed macro call: {name}")

def applyMacros(content: str) -> str:
    global macros
    for name, body in macros.items():
        pattern = re.compile(rf'{re.escape(name)}\(')
        parts = []
        position = 0
        while match := pattern.search(content, position):
            args, end = parseMacroArgs(content, match.end(), name)
            parts.append(content[position:match.start()])
            parts.append(body.format(*args))
            position = end
        parts.append(content[position:])
        content = "".join(parts)
    return content

def replaceIconImage(currentDirectory: Path, match: re.Match[str]) -> str:
    imagePath = currentDirectory / match.group(1)
    mediaType, encoding = mimetypes.guess_type(str(imagePath))
    if encoding is not None:
        raise ValueError(f"Encoded image files are not supported: {imagePath}")
    if mediaType is None:
        raise ValueError(f"Cannot determine media type for image: {imagePath}")
    imageContent = base64.b64encode(imagePath.read_bytes()).decode("ascii")
    return f'icon-image: "data:{mediaType};base64,{imageContent}"'

def importFile(currentDirectory: Path, match: re.Match[str]) -> str:
    relativePath = match.group(1)
    importPath = currentDirectory / relativePath
    importContent = preprocess(importPath)
    
    return f"/* import {relativePath} */\n{importContent}\n/* endimport {relativePath} */"

def preprocess(path: Path) -> str:
    currentDirectory = path.resolve().parent
    with open(path, "r", encoding="utf-8") as f:
        content = f.read()
    content = re.sub(
        r'icon-image:\s*"((?![a-zA-Z][a-zA-Z0-9+.-]*:)[^"\r\n]+)"',
        lambda match: replaceIconImage(currentDirectory, match),
        content,
    )
    content = re.sub(
        r'@import\s+"((?![a-zA-Z][a-zA-Z0-9+.-]*:)[^"\r\n]+)";',
        lambda match: importFile(currentDirectory, match),
        content
    )
    content = re.sub(
        r'@define\s+(\w+)\(([^)]*)\)\s*(.*)',
        lambda match: defineMacro(match),
        content
    )
    content = applyMacros(content)
    return content

if __name__ == "__main__":
    import sys
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <path to mapcss file>")
        sys.exit(1)
    path = Path(sys.argv[1])
    content = preprocess(path)
    print(content)
