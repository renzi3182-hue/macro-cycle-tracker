from pathlib import Path

from src.ui.theme import TOKENS


def test_browser_and_export_share_theme_tokens():
    css = (Path(__file__).parents[1] / "public/overview.css").read_text()
    for mode, tokens in TOKENS.items():
        block = css.split(f"html[data-overview-theme={mode}] {{", 1)[1].split("}", 1)[0]
        for key, value in tokens.items():
            assert f"--{key}:{value};" in block
