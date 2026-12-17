"""The scene-stills page: every exposition beside its still, or a refusal."""

import base64
import hashlib
from dataclasses import replace

import pytest

from vizops.outcome import Refused, Rendered
from vizops.sources import Page, load, pages
from vizops.stills.build import PNG, build, still_path

REGISTRY = """format = "vizops sources 1"

[[scene]]
id = "a"
title = "Scene <A>"
repo = "larsbx/x"
path = "p.json"
adapter = "typed_graph"
scene = "ClaimGraph"
why = "It matters for `C1` & <script>."
reading = ["Look at `a`."]
limits = "Not this."
written_against = "{digest}"

[[scene]]
id = "b"
title = "Scene B"
repo = "larsbx/x"
path = "q.json"
adapter = "typed_graph"
scene = "ClaimGraph"

[[name]]
term = "larsbx/x"
meaning = "A repository"
""".format(digest="0" * 64)
STILL = PNG + b"pixels"
PAGE = Page(id="scene-stills", title="T", repo="larsbx/math-vizops", path="vizops/sources.toml",
            builder="stills", also=("larsbx/math-vizops:wiki/images/a.png",))


@pytest.fixture
def estate(tmp_path):
    checkout = tmp_path / "math-vizops"
    (checkout / "vizops").mkdir(parents=True)
    (checkout / "vizops" / "sources.toml").write_text(REGISTRY, encoding="utf-8")
    (checkout / "wiki" / "images").mkdir(parents=True)
    (checkout / "wiki" / "images" / "a.png").write_bytes(STILL)
    return tmp_path


def test_the_page_carries_each_exposition_beside_its_embedded_still(estate, tmp_path):
    outcome = build(PAGE, estate, out=tmp_path / "out" / "scene-stills.html")
    assert isinstance(outcome, Rendered)
    html = (tmp_path / "out" / "scene-stills.html").read_text(encoding="utf-8")
    assert f"data:image/png;base64,{base64.b64encode(STILL).decode()}" in html
    assert "It matters for <code>C1</code> &amp; &lt;script&gt;." in html
    assert "<li>Look at <code>a</code>.</li>" in html
    assert "Scene &lt;A&gt;" in html
    assert 'id="b"' not in html  # no exposition, no section
    assert "<td><code>larsbx/x</code></td><td>A repository</td>" in html
    registry = hashlib.sha256(REGISTRY.encode()).hexdigest()
    assert f"vizops/sources.toml @ sha256:{registry[:12]}" in html
    assert f"sha256:{hashlib.sha256(STILL).hexdigest()[:12]}" in html


def test_a_missing_still_is_refused(estate, tmp_path):
    (estate / "math-vizops" / "wiki" / "images" / "a.png").unlink()
    outcome = build(PAGE, estate, out=tmp_path / "x.html")
    assert isinstance(outcome, Refused) and "a.png" in outcome.reason
    assert not (tmp_path / "x.html").exists()


def test_a_still_that_is_not_a_png_is_refused(estate, tmp_path):
    (estate / "math-vizops" / "wiki" / "images" / "a.png").write_bytes(b"GIF89a")
    outcome = build(PAGE, estate, out=tmp_path / "x.html")
    assert isinstance(outcome, Refused) and "not a PNG" in outcome.reason


@pytest.mark.parametrize("also", [(), ("larsbx/math-vizops:wiki/images/a.png", "larsbx/math-vizops:wiki/images/b.png")])
def test_also_must_list_exactly_the_stills_of_the_expositions(estate, tmp_path, also):
    outcome = build(replace(PAGE, also=also), estate, out=tmp_path / "x.html")
    assert isinstance(outcome, Refused) and "must list exactly" in outcome.reason


def test_a_registry_with_no_exposition_is_refused(estate, tmp_path):
    registry = estate / "math-vizops" / "vizops" / "sources.toml"
    registry.write_text(REGISTRY.split("why =")[0] + REGISTRY.split('written_against = "' + "0" * 64 + '"')[1],
                        encoding="utf-8")
    outcome = build(replace(PAGE, also=()), estate, out=tmp_path / "x.html")
    assert isinstance(outcome, Refused) and "carries an exposition" in outcome.reason


def test_a_dataset_is_refused(estate, tmp_path):
    assert isinstance(build(PAGE, estate, dataset=tmp_path, out=tmp_path / "x.html"), Refused)


def test_the_shipped_page_lists_the_stills_of_the_shipped_expositions():
    (page,) = [p for p in pages() if p.builder == "stills"]
    assert set(page.also) == {f"{page.repo}:{still_path(s)}" for s in load() if s.why}
