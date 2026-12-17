"""Checks for the scalable, print-ready A2 poster source."""
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[2]
POSTER = ROOT / "docs" / "poster" / "BULKA_v1_A2_poster.svg"
SVG_NS = "http://www.w3.org/2000/svg"
XLINK_NS = "http://www.w3.org/1999/xlink"


def test_poster_is_a_standalone_vector_svg():
    root = ET.parse(POSTER).getroot()

    assert root.tag == f"{{{SVG_NS}}}svg"
    assert root.attrib["width"] == "420mm"
    assert root.attrib["height"] == "594mm"
    assert root.attrib["viewBox"] == "0 0 1200 1697"
    assert root.attrib.get("role") == "img"
    assert root.find(f"{{{SVG_NS}}}title") is not None
    assert root.find(f"{{{SVG_NS}}}desc") is not None

    # Do not let product photos or linked image files creep back into the poster.
    assert not root.findall(f".//{{{SVG_NS}}}image")
    for element in root.iter():
        assert "href" not in element.attrib
        assert f"{{{XLINK_NS}}}href" not in element.attrib
