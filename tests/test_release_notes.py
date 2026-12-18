import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import release_notes

FIXTURES = Path(__file__).resolve().parent / "fixtures"
CARDS_URL = "https://www.odoo.com/odoo-20-1-release-notes"


def test_misnested_il_tag_splits_into_two_sibling_li_elements():
    """Upstream authoring typo: `<il>text1<li>text2</li></il>` must become two
    sibling `<li>` elements before parsing."""
    html = "<ul><il>text1<li>text2</li></il></ul>"
    fixed = release_notes.MISNESTED_IL_RE.sub(r"<li>\1</li><li>\2</li>", html)
    assert fixed == "<ul><li>text1</li><li>text2</li></ul>"


def _cards_html() -> str:
    return (FIXTURES / "release_notes_cards_sample.html").read_text(encoding="utf-8")


def test_card_markup_page_parses_and_skips_hero():
    outputs = release_notes.parse(_cards_html(), "21.0", CARDS_URL)
    assert set(outputs) == {"21.0/general.md", "21.0/localizations.md", "21.0/index.json"}
    index = json.loads(outputs["21.0/index.json"])
    assert index["item_count"] == 3
    ids = [[note["id"] for note in app["notes"]] for app in index["apps"]]
    assert ids == [
        ["21.0-general-accessibility-keyboard-navigation", "21.0-general-putaway-rules"],
        ["21.0-localizations-argentina"],
    ]
    assert (
        "## Putaway rules\n\n- Putaway rules now also apply to immediate transfers.\n"
        "- A new default putaway rule assigns products to the last used location.\n"
    ) in outputs["21.0/general.md"]
    assert (
        "**Accounting:**\n\n- Partner data enrichment now fetches official ARCA information via CUIT.\n\n"
        '**eCommerce:** A new "Final Consumer Max Amount" setting.'
    ) in outputs["21.0/localizations.md"]
    assert not any("Release notes" in value for value in outputs.values())


def test_item_after_non_anchored_h2_still_raises():
    stray = (
        '<section><h2>Related pages</h2><div class="col-lg-6"><div class="card">'
        '<div class="card-body"><p class="h4">Stray</p><p>x</p></div></div></div></section>'
    )
    html = _cards_html().replace("</section>\n</div>\n</section>", "</section>" + stray + "\n</div>\n</section>")
    assert stray in html
    with pytest.raises(release_notes.ReleaseNotesError, match="outside any anchored section"):
        release_notes.parse(html, "21.0", CARDS_URL)
