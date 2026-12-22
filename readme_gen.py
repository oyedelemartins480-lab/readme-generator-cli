"""Ask a few questions and write a clean README."""
from pathlib import Path

QUESTIONS = [("name", "Project name"), ("summary", "One-line summary"), ("install", "Install command"),
             ("usage", "Run command"), ("features", "Features (comma separated)")]


def build(a):
    parts = [f"# {a['name']}", a["summary"]]
    features = [f.strip() for f in a.get("features", "").split(",") if f.strip()]
    if features:
        parts.append("## Features\n\n" + "\n".join(f"- {f}" for f in features))
    for key, title in (("install", "Install"), ("usage", "Usage")):
        if a.get(key):
            parts.append(f"## {title}\n\n```bash\n{a[key]}\n```")
    return "\n\n".join(p for p in parts if p) + "\n"


if __name__ == "__main__":
    answers = {key: input(f"{label}: ").strip() for key, label in QUESTIONS}
    out = Path("README.generated.md")
    out.write_text(build(answers))
    print("wrote", out)
