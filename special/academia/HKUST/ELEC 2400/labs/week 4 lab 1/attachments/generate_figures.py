#!/usr/bin/env python
# /// script
# dependencies = [
#   "matplotlib>=3.9.0",
#   "numpy>=1.26",
#   "schemdraw[matplotlib,svgmath]==0.22",
# ]
# requires-python = ">=3.13.0"
# ///
"""Generate the SVG drawings that define the phase-measurement setup.

The series RC hookup and the Lissajous ellipse are written beside this script.
Wikimedia Commons has no figure of either; the closest matches lack what the
note reads from them:

- ``AC Source-R-C-Branches.svg`` draws the series RC loop with branch currents
  but no source symbol and no oscilloscope channels.
- ``Lissajous phase.svg`` places the ellipse on a phase wheel labeled in
  degrees, without the a and b distances.
"""

import argparse
from contextlib import contextmanager
from os import environ, fspath
from pathlib import Path

import matplotlib
import matplotlib.pyplot as plt
import numpy as np
import schemdraw.elements as elm
from schemdraw import Drawing

# matplotlib stamps every SVG with the current time; pinning the epoch makes a
# regenerated file byte-identical to the committed one.
environ.setdefault("SOURCE_DATE_EPOCH", "0")
# Pin the SVG element-id salt so a regenerated file is byte-identical to the
# committed one (matplotlib salts element ids with a fresh uuid4 per process).
matplotlib.rcParams["svg.hashsalt"] = "information.academia-ingest"


@contextmanager
def drawing_context():
    """Yield a Drawing, closing its matplotlib figure when the block exits."""
    d = Drawing()
    try:
        yield d
    finally:
        backend_fig = getattr(d, "fig", None)
        if backend_fig is not None:
            mpl_fig = getattr(backend_fig, "fig", backend_fig)
            plt.close(mpl_fig)


def _drop_svg_metadata(path: Path) -> None:
    """Drop the ``<metadata>`` block so a library upgrade cannot rewrite the file."""
    with open(path, "rb") as handle:
        data = handle.read()
    start = data.find(b"<metadata>")
    end = data.find(b"</metadata>")
    if start < 0 or end < 0:
        return
    end += len(b"</metadata>")
    if data[end : end + 1] == b"\n":
        end += 1
    while start > 0 and data[start - 1 : start] in (b" ", b"\t"):
        start -= 1
    with open(path, "wb") as handle:
        handle.write(data[:start] + data[end:])


def _normalise_text_output(svg: str) -> str:
    """Strip trailing spaces and tabs from every line, then end the text in one newline.

    The repository's hooks fix both at commit time, so a drawing that kept either
    would show up modified the moment it was committed.
    """
    lines = [line.rstrip(" \t\r") for line in svg.split("\n")]
    while lines and not lines[-1]:
        lines.pop()
    return "\n".join(lines) + "\n"


def _finalize(path: Path) -> None:
    """Drop the version stamp and write the drawing back normalised."""
    _drop_svg_metadata(path)
    _normalise_text_output_file(path)


def _normalise_text_output_file(path: Path) -> None:
    path.write_text(
        _normalise_text_output(path.read_text(encoding="utf-8")), encoding="utf-8"
    )


def generate_phase_measurement_circuit(output: Path) -> None:
    """Series RC hookup: source, node B, capacitor, node A, resistor, ground."""
    with drawing_context() as d:
        source = elm.SourceSin().up().label("$V_1(t)$", loc="top")
        d += source
        rail = elm.Line().right().at(source.end)
        d += rail
        d += elm.Dot().label("$B$", loc="top")
        # loc="left" rotates with the element and lands at the end of a vertical
        # one, so the value labels use loc="top", which sits screen-left.
        d += elm.Capacitor().down().label("$C$", loc="top")
        d += elm.Dot().label("$A$", loc="right")
        d += elm.Resistor().down().label("$R$", loc="top")
        bottom = elm.Line().left()
        d += bottom
        # The ground hangs on its own short lead off the bottom-left junction, so
        # the symbol ends a wire instead of sitting in the middle of one.
        d += elm.Dot().at(bottom.end)
        ground_lead = elm.Line().at(bottom.end).down().length(0.5)
        d += ground_lead
        d += elm.Ground().at(ground_lead.end)
        d += elm.Line().at(bottom.end).toy(source.start.y)
        d.save(fspath(output))
    _finalize(output)


def generate_lissajous_phase_ellipse(output: Path) -> None:
    """Lissajous ellipse marked with a, its vertical intercept, and b, its height."""
    # Semi-axes of an ellipse tilted 45 degrees: in the rotated frame its vertical
    # intercept is 2*a0*b0/hypot(a0, b0) and its greatest height hypot(a0, b0), and
    # the 2**0.5 into x and y shrinks both by the same factor.
    a0, b0 = 1.25, 0.4
    span = float(np.hypot(a0, b0))
    a_height = 2 * a0 * b0 / (span * 2**0.5)
    b_height = span / 2**0.5

    t = np.linspace(0, 2 * np.pi, 400)
    x = (a0 * np.cos(t) - b0 * np.sin(t)) / 2**0.5
    y = (a0 * np.cos(t) + b0 * np.sin(t)) / 2**0.5

    fig, ax = plt.subplots(figsize=(3.2, 2.6))
    ax.set_aspect("equal")
    ax.axis("off")
    ax.plot(x, y, color="black", lw=1.4)
    ax.plot([-1.6, 1.6], [0, 0], color="black", lw=1.2)
    ax.plot([0, 0], [-1.45, 1.45], color="black", lw=1.2)

    # a: arrow beside the axis, from the horizontal axis to the vertical intercept.
    ax.plot([-0.9, 0], [a_height, a_height], color="black", lw=0.8)
    ax.annotate(
        "",
        xy=(-0.7, 0),
        xytext=(-0.7, a_height),
        arrowprops=dict(arrowstyle="<->", color="black", lw=1.1),
    )
    ax.text(-0.85, a_height / 2, "$a$", ha="right", va="center", fontsize=13)

    # b: arrow outside the ellipse, so it does not cross the curve.
    ax.plot([0, 1.35], [b_height, b_height], color="black", lw=0.8)
    ax.annotate(
        "",
        xy=(1.3, 0),
        xytext=(1.3, b_height),
        arrowprops=dict(arrowstyle="<->", color="black", lw=1.1),
    )
    ax.text(1.45, b_height / 2, "$b$", ha="left", va="center", fontsize=13)

    ax.set_xlim(-1.7, 1.75)
    ax.set_ylim(-1.5, 1.5)
    fig.savefig(fspath(output), transparent=False, bbox_inches="tight")
    plt.close(fig)
    _finalize(output)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description=("Generate the ELEC 2400 lab 1(a) phase-measurement drawings (SVG)")
    )
    parser.add_argument(
        "outdir",
        nargs="?",
        help=(
            "output directory for generated SVGs; defaults to this script's "
            "attachments folder"
        ),
    )
    args = parser.parse_args(argv)

    outdir = Path(args.outdir) if args.outdir else Path(__file__).parent
    outdir.mkdir(parents=True, exist_ok=True)
    generate_phase_measurement_circuit(outdir / "phase_measurement_circuit.svg")
    generate_lissajous_phase_ellipse(outdir / "lissajous_phase_ellipse.svg")
    return 0


def __main__() -> None:
    """Entry point for running the script directly."""
    raise SystemExit(main())


if __name__ == "__main__":
    __main__()
