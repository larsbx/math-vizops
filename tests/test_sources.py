"""The manifest is the only place a source is named, and a missing artifact is
a refusal that says where it looked."""

import pytest

from vizops.adapters import ADAPTERS
from vizops.bridge import SPECIAL_ADAPTERS
from vizops.sources import MANIFEST, Scene, SourceError, by_id, load, module, names

MANIFEST_HEAD = 'format = "vizops sources 1"\n'
ENTRY = """
[[scene]]
id = "{id}"
title = "T"
repo = "larsbx/example"
path = "docs/graph.json"
adapter = "typed_graph"
scene = "ClaimGraph"
"""

EXPOSITION = """context = "c"
why = "w"
reading = ["r"]
limits = "l"
written_against = "{digest}"
"""
DIGEST = "0" * 64


def write(tmp_path, text):
    manifest = tmp_path / "sources.toml"
    manifest.write_text(text, encoding="utf-8")
    return manifest


def test_the_shipped_manifest_loads_and_every_adapter_exists():
    scenes = load()
    assert scenes
    assert len(by_id(scenes)) == len(scenes)
    assert {s.adapter for s in scenes} <= set(ADAPTERS) | set(SPECIAL_ADAPTERS)


def test_a_checkout_directory_is_the_repository_name():
    scene = Scene("i", "T", "larsbx/finite-mandelbrot-research", "docs/g.json", "typed_graph", "ClaimGraph")
    assert scene.artifact("/estate").as_posix() == "/estate/finite-mandelbrot-research/docs/g.json"


def test_a_missing_artifact_names_the_path_it_looked_for(tmp_path):
    scene = load()[0]
    with pytest.raises(SourceError, match=str(scene.artifact(tmp_path))):
        scene.read(tmp_path)


def test_an_empty_artifact_is_refused_rather_than_drawn(tmp_path):
    scene = load()[0]
    artifact = scene.artifact(tmp_path)
    artifact.parent.mkdir(parents=True)
    artifact.write_bytes(b"")
    with pytest.raises(SourceError, match="is empty"):
        scene.read(tmp_path)


def test_bytes_come_back_with_their_digest(tmp_path):
    scene = load()[0]
    artifact = scene.artifact(tmp_path)
    artifact.parent.mkdir(parents=True)
    artifact.write_bytes(b"{}")
    raw, digest = scene.read(tmp_path)
    assert raw == b"{}"
    assert digest == "44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a"


@pytest.mark.parametrize(
    "source,error",
    [
        ("def broken(:\n", "SyntaxError"),
        ("import definitely_missing_vizops_dependency\n", "ModuleNotFoundError"),
        ("raise RuntimeError('boom')\n", "RuntimeError"),
    ],
)
def test_module_execution_failures_are_refusals(tmp_path, source, error):
    checkout = tmp_path / "repo"
    path = checkout / "wake.py"
    checkout.mkdir()
    path.write_text(source, encoding="utf-8")
    with pytest.raises(SourceError, match=error):
        module(checkout, "wake.py")


def test_module_loading_does_not_swallow_process_control(tmp_path):
    checkout = tmp_path / "repo"
    path = checkout / "wake.py"
    checkout.mkdir()
    path.write_text("raise SystemExit(7)\n", encoding="utf-8")
    with pytest.raises(SystemExit) as stopped:
        module(checkout, "wake.py")
    assert stopped.value.code == 7


@pytest.mark.parametrize(
    "text,expected",
    [
        ('format = "vizops sources 0"\n', "expected 'vizops sources 1'"),
        (MANIFEST_HEAD, "no scenes"),
        (MANIFEST_HEAD + ENTRY.format(id="a") + ENTRY.format(id="a"), "declared twice"),
        (MANIFEST_HEAD + '[[scene]]\nid = "a"\n', "lacks title, repo, path, adapter, scene"),
        (MANIFEST_HEAD + ENTRY.format(id="a") + 'colour = "blue"\n', "unknown field(s) colour"),
        (MANIFEST_HEAD + ENTRY.format(id="a") + 'why = "w"\n', "lacks context, reading, limits, written_against"),
        (MANIFEST_HEAD + ENTRY.format(id="a") + EXPOSITION.format(digest="abc"), "not a sha256 hex digest"),
    ],
)
def test_a_malformed_manifest_is_refused(tmp_path, text, expected):
    with pytest.raises(SourceError, match=expected.replace("(", r"\(").replace(")", r"\)")):
        load(write(tmp_path, text))


@pytest.mark.parametrize("supplied_bytes", [False, True])
@pytest.mark.parametrize("postponed", [False, True])
def test_upstream_module_controls_its_own_annotation_semantics(tmp_path, supplied_bytes, postponed):
    checkout = tmp_path / "annotation_repo"
    checkout.mkdir()
    prefix = "from __future__ import annotations\n" if postponed else ""
    assertion = ('assert f.__annotations__["x"] == "A"\n' if postponed
                 else 'assert f.__annotations__["x"] is A\n')
    raw = (prefix + "class A: pass\ndef f(x: A): pass\n" + assertion).encode()
    path = checkout / "annotations.py"
    # Supplied bytes must govern execution even when on-disk code differs.
    path.write_bytes(b"raise RuntimeError('must use supplied bytes')\n" if supplied_bytes else raw)
    loaded = module(checkout, "annotations.py", raw=raw if supplied_bytes else None)
    annotation = loaded.f.__annotations__["x"]
    if postponed:
        assert annotation == "A"
    else:
        assert annotation is loaded.A


def test_an_exposition_loads_and_knows_which_revision_it_describes(tmp_path):
    (scene,) = load(write(tmp_path, MANIFEST_HEAD + ENTRY.format(id="a") + EXPOSITION.format(digest=DIGEST)))
    assert scene.reading == ("r",)
    assert not scene.exposition_stale(DIGEST)
    assert scene.exposition_stale("1" * 64)


def test_a_scene_without_an_exposition_is_never_stale(tmp_path):
    (scene,) = load(write(tmp_path, MANIFEST_HEAD + ENTRY.format(id="a")))
    assert not scene.exposition_stale("1" * 64)


@pytest.mark.parametrize("entries", [
    '[[name]]\nterm = "a"\n',
    '[[name]]\nterm = "a"\nmeaning = "m"\nnote = "n"\n',
    '[[name]]\nterm = "a"\nmeaning = "m"\n[[name]]\nterm = "a"\nmeaning = "n"\n',
])
def test_a_malformed_name_key_is_refused(tmp_path, entries):
    with pytest.raises(SourceError, match="term and a meaning"):
        names(write(tmp_path, MANIFEST_HEAD + entries))


def test_the_shipped_name_key_loads():
    assert {"C1", "PSC"} <= {n.term for n in names()}
