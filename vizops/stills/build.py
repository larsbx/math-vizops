"""The scene-stills page: each exposition beside its committed still.

    python -m vizops page scene-stills

The page reads two things from the math-vizops checkout, and nothing else:
the registry `vizops/sources.toml`, for every scene that carries an
exposition and for the `[[name]]` key, and each such scene's committed still
under wiki/images/. Both are read once, as bytes, and those bytes are what the
page is built from and stamped with; the stills are embedded as data URIs so
the page is one self-contained file. A scene's background picture,
wiki/images/<id>-context.png, is shown above its background text where it has
been committed.

The page's `also` must list exactly the stills, and committed background
pictures, of the scenes with an exposition. A registry that declares an exposition with no still beside it,
or lists a still no exposition uses, is refused, as is a still that is not a
PNG. The text is this repository's prose; each section names the source
revision its exposition was written against.
"""

from __future__ import annotations

import base64
import hashlib
import re
from html import escape
from pathlib import Path

from ..figure import CAVEAT, Provenance
from ..outcome import Outcome, Refused, Rendered
from ..sources import Page, Scene, SourceError, load, names, read_artifact
from ..surfaces import IMAGES, context_still

TEMPLATE = Path(__file__).resolve().parent / "templates" / "page.html"
PNG = b"\x89PNG\r\n\x1a\n"
#: Section accents, assigned by position.
ACCENTS = ("#e0607e", "#e07a3e", "#e3a33b", "#3fae8a", "#4f8fe6", "#9d8cf0")


def still_path(scene: Scene) -> str:
    return f"wiki/{IMAGES}/{scene.id}.png"


def context_path(scene: Scene) -> str:
    return f"wiki/{IMAGES}/{context_still(scene.id)}"


def paragraphs(text: str) -> str:
    return "".join(f"<p>{prose(block)}</p>" for block in text.split("\n\n") if block.strip())


def embedded(png: bytes, alt: str, cls: str = "") -> str:
    data = base64.b64encode(png).decode("ascii")
    return (f'<img class="{cls}" src="data:image/png;base64,{data}" alt="{escape(alt)}" '
            'width="1280" height="720" loading="lazy">')


def prose(text: str) -> str:
    """Escaped text, with `code` spans."""
    return re.sub(r"`([^`]+)`", r"<code>\1</code>", escape(text, quote=False))


def section(scene: Scene, png: bytes, digest: str, accent: str, background: bytes | None) -> str:
    items = "".join(f"<li>{prose(line)}</li>" for line in scene.reading)
    picture = embedded(background, f"{scene.title}: where it is") if background else ""
    return f"""<section class="band" id="{escape(scene.id)}" style="--c:{accent}">
  <div class="wrap">
    <h2>{prose(scene.title)}</h2>
    <p class="src">Drawn from <code>{escape(scene.repo)}/{escape(scene.path)}</code></p>
    <div class="background"><h3>The background</h3>{picture}{paragraphs(scene.context)}</div>
    <h3>The figure</h3>
    <div class="grid">
      {embedded(png, scene.title, "still")}
      <div><h3>Why it matters</h3>{paragraphs(scene.why)}</div>
    </div>
    <div class="grid">
      <div><h3>What to read in it</h3><ul>{items}</ul></div>
      <div><p class="not"><strong>What it can't show.</strong> {prose(scene.limits)}</p>
      <p class="src">Exposition written against the source at <code>sha256:{scene.written_against[:12]}</code>;
      still <code>sha256:{digest[:12]}</code>.</p></div>
    </div>
  </div>
</section>
"""


def build(page: Page, sources: Path, *, dataset: Path | None = None,
          out: Path = Path("scene-stills.html")) -> Outcome:
    """Read the registry and the stills, and write the page -- or say why not."""
    if dataset is not None:
        return Refused(page.id, "this page reads the registry and committed stills, not a dataset; drop --dataset")
    checkout = Path(sources) / page.checkout
    try:
        raw, digest = read_artifact(page.id, page.repo, page.path, checkout)
        text = raw.decode("utf-8")
        told = tuple(s for s in load(checkout / page.path, text=text) if s.why)
        key = names(checkout / page.path, text=text)
        if not told:
            raise SourceError(f"{page.id}: no scene in {page.path} carries an exposition")
        backgrounds = {s.id: context_path(s) for s in told if (checkout / context_path(s)).is_file()}
        wanted = {f"{page.repo}:{p}" for p in (*map(still_path, told), *backgrounds.values())}
        if set(page.also) != wanted:
            raise SourceError(f"{page.id}: `also` must list exactly the stills of the scenes with an "
                              f"exposition; missing {sorted(wanted - set(page.also))}, "
                              f"extra {sorted(set(page.also) - wanted)}")
        stills = [read_artifact(page.id, page.repo, still_path(s), checkout) for s in told]
        pictures = {i: read_artifact(page.id, page.repo, p, checkout)[0] for i, p in backgrounds.items()}
        bad = [still_path(s) for s, (png, _) in zip(told, stills) if not png.startswith(PNG)]
        bad += [backgrounds[i] for i, png in pictures.items() if not png.startswith(PNG)]
        if bad:
            raise SourceError(f"{page.id}: not a PNG: {', '.join(bad)}")
    except UnicodeDecodeError as err:
        return Refused(page.id, f"{page.repo}/{page.path} is not UTF-8: {err}")
    except SourceError as refusal:
        return Refused(page.id, str(refusal))
    rows = "".join(f"<tr><td><code>{escape(n.term)}</code></td><td>{prose(n.meaning)}</td></tr>" for n in key)
    sections = "".join(section(s, png, d, ACCENTS[i % len(ACCENTS)], pictures.get(s.id))
                       for i, (s, (png, d)) in enumerate(zip(told, stills)))
    stamp = f"{Provenance(page.repo, page.path, digest).stamp} · {CAVEAT}"
    html = (TEMPLATE.read_text(encoding="utf-8")
            .replace("__NAMES__", rows).replace("__SECTIONS__", sections).replace("__STAMP__", escape(stamp)))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    return Rendered(page.id, str(out), hashlib.sha256(out.read_bytes()).hexdigest())
