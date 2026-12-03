#!/usr/bin/env python
# /// script
# dependencies = [
#   "matplotlib>=3.9.0",
#   "schemdraw[matplotlib,svgmath]==0.22",
# ]
# requires-python = ">=3.13.0"
# ///
"""Generate the SVG drawing that defines the loading-effect hookup.

The SVG is written beside this script. Wikimedia Commons has no figure of this
hookup; the closest match omits what the note reads from it:

- ``Voltage divider-loaded.svg`` loads one divider's lower branch, with no
  instrument enclosure and no second divider.
"""

import argparse
from contextlib import contextmanager
from os import environ, fspath
from pathlib import Path

import matplotlib
import matplotlib.pyplot as plt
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


def generate_loading_effect_circuit(output: Path) -> None:
    """Two dividers fed by one source, with the instrument drawn as Rin.

    The second divider runs upward from the middle line, so node B lands between
    R4 below it and R3 above it.
    """
    with drawing_context() as d:
        # loc="left" rotates with the element and lands at the end of a vertical
        # one, so the value labels use loc="top", which sits screen-left.
        source = elm.SourceV().up().label("$V_1$", loc="top")
        d += source
        d += elm.Dot().at(source.end).label("$C$", loc="top")
        rail = elm.Line().right()
        d += rail
        d += elm.Resistor().down().label("$R_1$", loc="top")
        d += elm.Dot().label("$A$", loc="left")
        d += elm.Resistor().down().label("$R_2$", loc="top")
        d += elm.Line().right()
        d += elm.Resistor().up().label("$R_4$", loc="top")
        bdot = elm.Dot().label("$B$", loc="left")
        d += bdot
        d += elm.Resistor().up().label("$R_3$", loc="top")
        d += elm.Line().tox(rail.end.x)
        wire = elm.Line().at(bdot.end).right()
        d += wire
        rin = elm.Resistor().at(wire.end).down().label("$R_{in}$", loc="top")
        d += rin
        d += elm.Line().left()
        drop = elm.Line().at(source.start).toy(rin.end.y)
        d += drop
        d += elm.Ground().at(drop.end)
        d += elm.Line().right()
        d += (
            # The box takes Rin's label with it: drawn around the body alone, its
            # left edge cuts through Rin.
            elm.EncircleBox(
                [rin],
                padx=0.4,
                pady=0.4,
                cornerradius=0,
                includelabels=True,
                ls="dashed",
            ).label("DMM or oscilloscope", loc="top")
        )
        d.save(fspath(output))
    _finalize(output)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description=("Generate the ELEC 2400 lab 1(b) loading-effect drawing (SVG)")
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
    generate_loading_effect_circuit(outdir / "loading_effect_circuit.svg")
    return 0


def __main__() -> None:
    """Entry point for running the script directly."""
    raise SystemExit(main())


if __name__ == "__main__":
    __main__()
