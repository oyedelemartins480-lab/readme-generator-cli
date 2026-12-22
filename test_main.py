from readme_gen import build


def test_build():
    md = build({"name": "X", "summary": "Does y", "usage": "python x.py", "features": "a, b"})
    assert md.startswith("# X") and "- b" in md and "## Install" not in md
