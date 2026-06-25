from pathlib import Path

IGNORE = {".git", "venv", "__pycache__", "node_modules", ".env"}
CODE_EXTENSIONS = {".py", ".js", ".ts", ".java", ".cpp", ".c", ".go", ".rs", ".rb", ".php"}

def scan_project(path: str = ".") -> dict:
    root = Path(path)
    structure = []
    code_samples = []
    languages = set()

    for file in root.rglob("*"):
        if any(part in IGNORE for part in file.parts):
            continue
        if file.is_file():
            relative = str(file.relative_to(root))
            structure.append(relative)

            if file.suffix in CODE_EXTENSIONS:
                languages.add(file.suffix)
                if len(code_samples) < 3:
                    try:
                        content = file.read_text(encoding="utf-8", errors="ignore")
                        code_samples.append(f"### {relative}\n{content[:500]}")
                    except:
                        pass

    return {
        "structure": structure,
        "languages": list(languages),
        "code_samples": code_samples,
    }