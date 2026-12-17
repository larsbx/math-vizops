"""The context still for the 3/7 wake scene: where the 3/7 bulb is in the Mandelbrot set.

    python tools/mandelbrot_context.py wiki/images/wake-cycle-3-7-context.png

Left, the whole set with a box around the 3/7 bulb; right, inside the box, with
the bulb's root marked. On both, the external rays at angles 41/127 and 42/127,
traced numerically, run in from outside and land at the root. Everything here is
a numerical display aid, not a certificate of anything: the set is an
escape-time picture, the rays are Newton-traced, and the root is placed with the
main-cardioid formula c = e^{2πiθ}/2 − e^{4πiθ}/4 at θ = 3/7. A development
tool, run by hand; it needs numpy, which vizops itself does not.
"""

import struct
import sys
import zlib
from fractions import Fraction
from pathlib import Path

import numpy as np

THETA = 3 / 7
ROOT = np.exp(2j * np.pi * THETA) / 2 - np.exp(4j * np.pi * THETA) / 4
TANGENT = 1j * np.exp(2j * np.pi * THETA) / 2 * (1 - np.exp(2j * np.pi * THETA))
OUTWARD = -1j * TANGENT / abs(TANGENT)
ZOOM = (complex(-0.6405, 0.4355), 0.05)
WHOLE = (-0.6 + 0j, 1.35)
W, H, GAP = 1280, 720, 16
RAYS = (Fraction(41, 127), Fraction(42, 127))
# The scene's own legend colours: yellow for the characteristic angles, violet for the landing.
BG, INK, GLOW, FRAME = (26, 26, 25), (232, 234, 238), (70, 82, 104), (143, 141, 135)
YELLOW, VIOLET = (201, 133, 0), (144, 133, 233)


def escape(center: complex, half: float, w: int, h: int, iters: int) -> tuple[np.ndarray, np.ndarray]:
    """Exterior distance to the set in pixels (inf inside), and the mask of points that never escaped."""
    hh = half * h / w
    c = (np.linspace(center.real - half, center.real + half, w)[None, :]
         + 1j * np.linspace(center.imag + hh, center.imag - hh, h)[:, None])
    # dz is carried as dz * e^-scale: slow escapers would otherwise overflow it to inf.
    z, dz, scale = np.zeros_like(c), np.zeros_like(c), np.zeros(c.shape)
    dist, alive = np.full(c.shape, np.inf), np.ones(c.shape, bool)
    for _ in range(iters):
        dz[alive] = 2 * z[alive] * dz[alive] + np.exp(-scale[alive])
        z[alive] = z[alive] ** 2 + c[alive]
        big = alive & (np.abs(dz) > 1e100)
        dz[big] /= 1e100
        scale[big] += np.log(1e100)
        out = alive & (np.abs(z) > 1e6)
        r = np.abs(z[out])
        dist[out] = np.exp(np.log(r * np.log(r)) - np.log(np.abs(dz[out])) - scale[out])
        alive &= ~out
    return dist / (2 * half / w), alive


def shade(center: complex, half: float, w: int, h: int, iters: int) -> np.ndarray:
    """The set in ink; filaments drawn by distance, under a pixel wide; a faint halo."""
    px, inside = escape(center, half, w, h, iters)
    ink = np.clip(1.5 - 2 * px, 0, 1)
    ink[inside] = 1
    halo = np.clip(1 - np.log1p(px) / np.log1p(400), 0, 1) ** 4 * 0.35
    weight = np.maximum(ink, 0)[..., None]
    rgb = np.array(BG) * (1 - halo[..., None]) + np.array(GLOW) * halo[..., None]
    return rgb * (1 - weight) + np.array(INK) * weight


def ray(theta: Fraction, radius: float = 64.0, sharpness: int = 8, depth: int = 1200) -> list[complex]:
    """Points along the parameter ray at angle theta, from radius outward-in, by Newton's method.

    The j-th point solves f_c^n(c) = r^(2^n) e^(2πi 2^n θ) with r = radius^(2^(-j/S)) and
    n = ceil(j/S): the Böttcher coordinate of c is r e^(2πiθ) to within the escape approximation.
    """
    c, out = complex(radius * np.cos(2 * np.pi * theta), radius * np.sin(2 * np.pi * theta)), []
    for j in range(1, depth * sharpness + 1):
        n = -(-j // sharpness)
        target = radius ** (2.0 ** (n - j / sharpness)) * np.exp(2j * np.pi * float(theta * 2 ** n % 1))
        for _ in range(16):
            z, dz = 0j, 0j
            for _ in range(n + 1):  # f_c^n(c) = f_c^(n+1)(0)
                dz, z = 2 * z * dz + 1, z * z + c
            step = (z - target) / dz
            c -= step
            if abs(step) < 1e-15 * max(1, abs(c)):
                break
        out.append(c)
    return out


def pixel(z: complex, center: complex, half: float, w: int, h: int) -> tuple[int, int]:
    hh = half * h / w
    return round((z.real - center.real + half) / (2 * half) * (w - 1)), round((center.imag + hh - z.imag) / (2 * hh) * (h - 1))


def box(rgb: np.ndarray, a: tuple[int, int], b: tuple[int, int], width: int = 2) -> None:
    (x0, y0), (x1, y1) = a, b
    for d in range(width):
        rgb[y0 + d, x0:x1 + 1] = rgb[y1 - d, x0:x1 + 1] = FRAME
        rgb[y0:y1 + 1, x0 + d] = rgb[y0:y1 + 1, x1 - d] = FRAME


def ring(rgb: np.ndarray, at: tuple[int, int], radius: float, colour: tuple[int, int, int], width: float = 2.5) -> None:
    yy, xx = np.indices(rgb.shape[:2])
    d = np.hypot(xx - at[0], yy - at[1])
    rgb[np.abs(d - radius) < width / 2] = colour


def polyline(rgb: np.ndarray, points: list[complex], view: tuple[complex, float], colour: tuple[int, int, int], width: float = 2.0) -> None:
    """Stroke the path through points, sampled densely enough to stay unbroken at this view's scale."""
    h, w = rgb.shape[:2]
    center, half = view
    yy, xx = np.indices((h, w))
    for a, b in zip(points, points[1:]):
        (x0, y0), (x1, y1) = (pixel(p, center, half, w, h) for p in (a, b))
        if max(abs(x0 - w / 2), abs(x1 - w / 2)) > 4 * w or max(abs(y0 - h / 2), abs(y1 - h / 2)) > 4 * h:
            continue
        for s in np.linspace(0, 1, max(2, int(np.hypot(x1 - x0, y1 - y0)) + 1)):
            x, y = x0 + s * (x1 - x0), y0 + s * (y1 - y0)
            if -w <= x < 2 * w and -h <= y < 2 * h:
                lo_x, lo_y = max(0, int(x - width)), max(0, int(y - width))
                hi_x, hi_y = min(w, int(x + width) + 2), min(h, int(y + width) + 2)
                if lo_x < hi_x and lo_y < hi_y:
                    patch = np.hypot(xx[lo_y:hi_y, lo_x:hi_x] - x, yy[lo_y:hi_y, lo_x:hi_x] - y) <= width / 2
                    rgb[lo_y:hi_y, lo_x:hi_x][patch] = colour


def png(rgb: np.ndarray) -> bytes:
    raw = np.asarray(rgb, np.uint8)
    rows = b"".join(b"\0" + raw[y].tobytes() for y in range(raw.shape[0]))
    chunk = lambda kind, data: (struct.pack(">I", len(data)) + kind + data
                                + struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF))
    header = struct.pack(">IIBBBBB", raw.shape[1], raw.shape[0], 8, 2, 0, 0, 0)
    return b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", header) + chunk(b"IDAT", zlib.compress(rows, 9)) + chunk(b"IEND", b"")


def figure() -> np.ndarray:
    pw = (W - 3 * GAP) // 2
    ph = H - 2 * GAP
    rays = [ray(theta) for theta in RAYS]
    left = shade(*WHOLE, pw, ph, 300)
    zc, zh = ZOOM
    for path in rays:
        polyline(left, path, WHOLE, YELLOW, 1.6)
    box(left, pixel(zc - zh + 1j * zh * ph / pw, *WHOLE, pw, ph), pixel(zc + zh - 1j * zh * ph / pw, *WHOLE, pw, ph))
    right = shade(zc, zh, pw, ph, 1500)
    for path in rays:
        polyline(right, path, ZOOM, YELLOW, 2.2)
    ring(right, pixel(ROOT, zc, zh, pw, ph), 9, VIOLET)
    canvas = np.empty((H, W, 3))
    canvas[:] = BG
    canvas[GAP:GAP + ph, GAP:GAP + pw] = left
    canvas[GAP:GAP + ph, 2 * GAP + pw:2 * GAP + 2 * pw] = right
    return canvas


if __name__ == "__main__":
    out = Path(sys.argv[1])
    out.write_bytes(png(figure()))
    print(f"wrote {out}; root c = {ROOT.real:.6f}{ROOT.imag:+.6f}i")
