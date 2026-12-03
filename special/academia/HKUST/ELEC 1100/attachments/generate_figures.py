#!/usr/bin/env python
# /// script
# dependencies = [
#   "anyio>=3.6.0",
#   "asyncer>=0.0.17",
#   "matplotlib>=3.9.0",
#   "schemdraw[matplotlib,svgmath]>=0.22",
#   "uvloop>=0.22.0; platform_system != 'Windows'",
#   "winloop>=0.5.0; platform_system == 'Windows'",
# ]
# requires-python = ">=3.13.0"
# ///
"""Draw the ELEC 1100 circuit and component diagrams as SVG files.

Each drawing is written into the ``attachments`` directory beside this script.
"""

import argparse
from collections.abc import Callable
from contextlib import contextmanager
from multiprocessing import Pool
from os import cpu_count, environ, fspath

import matplotlib
import matplotlib.pyplot as plt
import schemdraw.elements as elm
from anyio import Path
from asyncer import runnify
from schemdraw import Drawing

# Reproducible SVG output. matplotlib salts element ids with a fresh uuid4 and
# stamps the file with the current time, so both are pinned here; changing the
# salt rewrites every drawing. Module level, because Pool workers re-import
# this module under macOS spawn.
environ.setdefault("SOURCE_DATE_EPOCH", "0")
matplotlib.rcParams["svg.hashsalt"] = "information.academia-ingest"

# matplotlib is process-heavy, so cap the pool.
_MAX_POOL_WORKERS = min(4, cpu_count() or 1)


@contextmanager
def drawing_context():
    """Yield a Drawing whose matplotlib figure is closed on exit."""
    d = Drawing()
    try:
        yield d
    finally:
        backend_fig = getattr(d, "fig", None)
        if backend_fig is not None:
            # the mpl backend's Figure wrapper holds the matplotlib Figure as .fig
            mpl_fig = getattr(backend_fig, "fig", backend_fig)
            plt.close(mpl_fig)


def generate_series_resistor(output: Path) -> None:
    """Draw a closed series loop of a source and three resistors."""
    with drawing_context() as d:
        d += elm.SourceV().up().label("V")
        d += elm.Resistor().right().label("R1")
        d += elm.Resistor().down().label("R2")
        d += elm.Resistor().left().label("R3")
        d.save(fspath(output))


def generate_parallel_resistor(output: Path) -> None:
    """Draw a voltage source feeding two parallel resistors."""
    with drawing_context() as d:
        d += elm.SourceV().up().label("V")
        d += elm.Line().right(2)
        # both branches hang from the same top junction
        d.push()
        d += elm.Resistor().down().label("R1")
        d += elm.Line().left(2)
        d.pop()
        d += elm.Line().right(2)
        d += elm.Resistor().down().label("R2")
        d += elm.Line().left(4)
        d.save(fspath(output))


def generate_kcl_node(output: Path) -> None:
    """Draw the KCL junction node with four labeled currents."""
    with drawing_context() as d:
        d += elm.Dot()
        d.push()
        d.move(-2, 0)
        d += elm.Arrow().right(2).label("I1")
        d.pop()
        d.push()
        d.move(2, 0)
        d += elm.Arrow().left(2).label("I2")
        d.pop()
        d.push()
        d += elm.Arrow().up(2).label("I3")
        d.pop()
        d.push()
        d += elm.Arrow().down(2).label("I4")
        d.pop()
        d.save(fspath(output))


def generate_kvl_loop(output: Path) -> None:
    """Draw a series loop with a mesh arrow marking the KVL traversal direction."""
    with drawing_context() as d:
        d += elm.SourceV().up().label("V")
        d += elm.Resistor().right().label("R1")
        d += elm.Resistor().down().label("R2")
        d += elm.Line().left().label("R3")
        # the loop is 3 units square, so (1.5, 1.5) centers the arrow in it
        d += elm.LoopArrow(direction="ccw").at((1.5, 1.5)).label("loop")
        d.save(fspath(output))


def generate_two_branch(output: Path) -> None:
    """Draw a 5 V source across a two-branch network."""
    with drawing_context() as d:
        d += elm.SourceV().up().label("5V")
        d += elm.Line().right(2)
        d.push()
        d += elm.Resistor().right().label("R1\n50Ω")
        d += elm.Resistor().down().label("R2\n75Ω")
        d += elm.Line().left(5)
        # pop back to the top junction, where the third branch hangs
        d.pop()
        d += elm.Resistor().down().label("R3\n25Ω")
        d += elm.Ground()
        d.save(fspath(output))


def generate_bridge_two_sources(output: Path) -> None:
    """Draw a bridge driven by two sources through a shared resistor."""
    with drawing_context() as d:
        d += elm.Dot().label("X")

        d += elm.Resistor().down().label("1Ω")
        d += elm.Ground()
        d += elm.Line().left()
        d += elm.SourceV().up().label("6V")
        d += elm.Resistor().right().label("2Ω")

        d += elm.SourceV().right().reverse().label("10V")
        d += elm.Resistor().down().label("2Ω")
        d += elm.Line().left()

        d.save(fspath(output))


def generate_symbol_resistor(output: Path) -> None:
    """Draw the resistor symbol."""
    with drawing_context() as d:
        d += elm.Resistor().right().label("R")
        d.save(fspath(output))


def generate_symbol_capacitor(output: Path) -> None:
    """Draw the capacitor symbol."""
    with drawing_context() as d:
        d += elm.Capacitor().right().label("C")
        d.save(fspath(output))


def generate_symbol_diode(output: Path) -> None:
    """Draw the diode symbol with its anode and cathode marked."""
    with drawing_context() as d:
        d += elm.Dot().label("anode")
        d += elm.Line().right(0.5)
        d += elm.Diode().right().label("diode")
        d += elm.Line().right(0.5)
        d += elm.Dot().label("cathode")
        d.save(fspath(output))


def generate_symbol_zener(output: Path) -> None:
    """Draw the Zener diode symbol."""
    with drawing_context() as d:
        d += elm.Zener().right().label("Zener")
        d.save(fspath(output))


def generate_symbol_voltage_source(output: Path) -> None:
    """Draw the DC voltage source symbol."""
    with drawing_context() as d:
        d += elm.SourceV().right().label("$V$")
        d.save(fspath(output))


def generate_symbol_ground(output: Path) -> None:
    """Draw the ground symbol."""
    with drawing_context() as d:
        d += elm.Ground()
        d.save(fspath(output))


def generate_symbol_npn(output: Path) -> None:
    """Draw the NPN symbol with leads on B, C and E."""
    with drawing_context() as d:
        bjt = elm.BjtNpn(circle=True).label("NPN")
        d += bjt
        d += elm.Line().length(0.5).at(bjt.base).left().label("B")
        d += elm.Line().length(0.5).at(bjt.collector).up().label("C")
        d += elm.Line().length(0.5).at(bjt.emitter).down().label("E")
        d.save(fspath(output))


def generate_symbol_pnp(output: Path) -> None:
    """Draw the PNP symbol with leads on B, C and E."""
    with drawing_context() as d:
        bjt = elm.BjtPnp(circle=True).label("PNP")
        d += bjt
        d += elm.Line().length(0.5).at(bjt.base).left().label("B")
        d += elm.Line().length(0.5).at(bjt.collector).down().label("C")
        d += elm.Line().length(0.5).at(bjt.emitter).up().label("E")
        d.save(fspath(output))


def generate_equivalent_npn(output: Path) -> None:
    """Draw the NPN equivalent, with the B–E diode reversed so its anode sits at B."""
    with drawing_context() as d:
        d += elm.Dot().label("C")
        d += elm.SourceControlledI().down().label(r"$\beta I_B$")
        d.push()
        d += elm.Line().down()
        d += elm.Dot().label("E", loc="bottom")

        d.pop()
        d += elm.Diode().left().reverse().label("B–E")
        d += elm.Dot().label("B")

        d.save(fspath(output))


def generate_equivalent_pnp(output: Path) -> None:
    """Draw the PNP equivalent, whose E–B diode needs no reversal."""
    with drawing_context() as d:
        d += elm.Dot().label("E")
        d += elm.Line().down()
        d.push()
        d += elm.SourceControlledI().down().label(r"$\beta I_B$")
        d += elm.Dot().label("C", loc="bottom")

        d.pop()
        d += elm.Diode().left().label("E–B")
        d += elm.Dot().label("B")

        d.save(fspath(output))


def generate_series_diode_resistor(output: Path) -> None:
    """Draw a series source, resistor and diode loop."""
    with drawing_context() as d:
        d += elm.Ground()
        d += elm.SourceV().up().label("$V_S$")
        d += elm.Resistor().right().label("R")
        d += elm.Diode().down().label("$V_D$")
        d += elm.Line().left()
        d.save(fspath(output))


def generate_zener_clamp(output: Path) -> None:
    """Draw a Zener clamp regulator: series resistor, Zener and load in parallel."""
    with drawing_context() as d:
        d += elm.Ground()
        d += elm.SourceV().up().label("$V_{in}$")
        d += elm.Resistor().right().label("$R_S$")
        d += elm.Dot().label("$V_{node}$")
        d.push()
        d += elm.Zener().down().reverse().label("$V_Z$")
        d += elm.Line().left()
        d.pop()
        d.push()
        d += elm.Line().right(1.5)
        d += elm.Resistor().down().label("$R_L$")
        d += elm.Line().left(1.5)
        d.pop()
        d.save(fspath(output))


def generate_npn_low_side_switch(output: Path) -> None:
    """Draw an NPN low-side switch: load above the collector, emitter grounded."""
    with drawing_context() as d:
        q = elm.BjtNpn(circle=True).label("Q")
        d += q

        d += elm.Resistor().at(q.collector).up().label("load")
        d += elm.SourceV().left().reverse().label(R"$V_{\mathrm{CC}}$")
        d += elm.Ground()

        d += elm.Ground().at(q.emitter)

        d += elm.Resistor().at(q.base).left().label("$R_B$")
        d += elm.SourceV().up().reverse().label(R"$V_{\mathrm{IN}}$")
        d += elm.Ground().left()

        d.save(fspath(output))


def generate_h_bridge(output: Path) -> None:
    """Draw an H-bridge of two PNP and two NPN switches around a motor.

    The motor is drawn first as a plain line, and each rail hangs off one of its ends.
    """
    with drawing_context() as d:
        motor = elm.Line().right(2).label("motor")
        d += motor

        d.push()
        d += elm.Line().at(motor.start).up().length(1)
        d += elm.BjtPnp(circle=True).anchor("collector").right().label("S1")
        d += elm.SourceV().up().reverse().label(R"$V_{\mathrm{cc}}$")
        d.pop()
        d += elm.Line().at(motor.start).down().length(1)
        bjt = elm.BjtNpn(circle=True).anchor("collector").right().label("S3")
        d += bjt
        d += elm.Ground().at(bjt.emitter)

        d.push()
        d += elm.Line().at(motor.end).up().length(1)
        d += elm.BjtPnp(circle=True).anchor("collector").right().reverse().label("S2")
        d += elm.SourceV().up().reverse().label(R"$V_{\mathrm{cc}}$")
        d.pop()
        d += elm.Line().at(motor.end).down().length(1)
        bjt = elm.BjtNpn(circle=True).anchor("collector").right().reverse().label("S4")
        d += bjt
        d += elm.Ground().at(bjt.emitter)

        d.save(fspath(output))


def generate_74hc14_pinout(output: Path) -> None:
    """Draw the 74HC14 hex inverter pinout for the 14-pin DIP.

    Pins are listed bottom-up per side, which puts pin 1 at the top left.
    """
    with drawing_context() as d:
        ic = elm.Ic(
            size=(3, 6),
            pins=[
                elm.IcPin(name="7\nGND", side="L", anchorname="gnd"),
                elm.IcPin(name="6\n3Y", side="L", anchorname="p6"),
                elm.IcPin(name="5\n3A", side="L", anchorname="p5"),
                elm.IcPin(name="4\n2Y", side="L", anchorname="p4"),
                elm.IcPin(name="3\n2A", side="L", anchorname="p3"),
                elm.IcPin(name="2\n1Y", side="L", anchorname="p2"),
                elm.IcPin(name="1\n1A", side="L", anchorname="p1"),
                elm.IcPin(name="8\n4Y", side="R", anchorname="p8"),
                elm.IcPin(name="9\n4A", side="R", anchorname="p9"),
                elm.IcPin(name="10\n5Y", side="R", anchorname="p10"),
                elm.IcPin(name="11\n5A", side="R", anchorname="p11"),
                elm.IcPin(name="12\n6Y", side="R", anchorname="p12"),
                elm.IcPin(name="13\n6A", side="R", anchorname="p13"),
                elm.IcPin(name="14\nVCC", side="R", anchorname="vcc"),
            ],
        ).label("74HC14\nhex\ninverter")
        d += ic
        d.save(fspath(output))


def generate_l293_block(output: Path) -> None:
    """Draw the L293 dual H-bridge driver block for the 16-pin DIP.

    Pins are listed bottom-up per side, which puts pin 1 at the top left.
    """
    with drawing_context() as d:
        ic = elm.Ic(
            size=(4, 7),
            pins=[
                elm.IcPin(name="8\nVS", side="L", anchorname="vs"),
                elm.IcPin(name="7\nIN_2", side="L", anchorname="in2"),
                elm.IcPin(name="6\nOUT_2", side="L", anchorname="out2"),
                elm.IcPin(name="5\nGND", side="L", anchorname="gnd2"),
                elm.IcPin(name="4\nGND", side="L", anchorname="gnd1"),
                elm.IcPin(name="3\nOUT_1", side="L", anchorname="out1"),
                elm.IcPin(name="2\nIN_1", side="L", anchorname="in1"),
                elm.IcPin(name="1\nEN_12", side="L", anchorname="en12"),
                elm.IcPin(name="9\nEN_34", side="R", anchorname="en34"),
                elm.IcPin(name="10\nIN_3", side="R", anchorname="in3"),
                elm.IcPin(name="11\nOUT_3", side="R", anchorname="out3"),
                elm.IcPin(name="12\nGND", side="R", anchorname="gnd3"),
                elm.IcPin(name="13\nGND", side="R", anchorname="gnd4"),
                elm.IcPin(name="14\nOUT_4", side="R", anchorname="out4"),
                elm.IcPin(name="15\nIN_4", side="R", anchorname="in4"),
                elm.IcPin(name="16\nVCC", side="R", anchorname="vcc"),
            ],
        ).label("L293\ndual\nH-bridge")
        d += ic
        d.save(fspath(output))


def generate_three_pin_regulator(output: Path) -> None:
    """Draw a 7805-style 3-pin regulator with input and output capacitors."""
    with drawing_context() as d:
        reg = elm.Ic(
            size=(3, 2),
            pins=[
                elm.IcPin(name="IN", side="L", anchorname="v_in"),
                elm.IcPin(name="OUT", side="R", anchorname="v_out"),
                elm.IcPin(name="GND", side="B", anchorname="gnd"),
            ],
        ).label("REG\n5V")
        d += reg

        d += elm.Line().left(0.5).at(reg.v_in)
        d += elm.Dot().label(R"$V_{\mathrm{in}}$")
        d += elm.Capacitor().down().label(R"$C_{\mathrm{in}}$")
        d += elm.Ground()

        d += elm.Line().right(0.5).at(reg.v_out)
        d += elm.Dot().label(R"$V_{\mathrm{out}}$")
        d += elm.Capacitor().down().label(R"$C_{\mathrm{out}}$")
        d += elm.Ground()

        d += elm.Ground().at(reg.gnd)

        d.save(fspath(output))


def _normalise_text_output(text: str) -> str:
    """Strip trailing spaces and tabs from every line, then end the text in one newline.

    The repository's hooks fix both at commit time, so a drawing that kept either
    would show up modified the moment it was committed.
    """
    lines = [line.rstrip(" \t\r") for line in text.split("\n")]
    while lines and not lines[-1]:
        lines.pop()
    return "\n".join(lines) + "\n"


def _normalise_text_output_file(path: Path) -> None:
    """Write ``path`` back through :func:`_normalise_text_output`.

    Built-in :func:`open` rather than ``anyio.Path``: its ``read_text`` and
    ``write_text`` are coroutines, and the pool workers call this synchronously.
    """
    with open(path, "rb") as handle:
        text = handle.read().decode("utf-8")
    with open(path, "wb") as handle:
        handle.write(_normalise_text_output(text).encode("utf-8"))


def _drop_svg_metadata(path: Path) -> None:
    """Remove the RDF block that stamps the library version into the file.

    Otherwise a matplotlib upgrade rewrites every drawing here, changed or not.
    """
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


def _run_generator(args: tuple[Callable[[Path], None], Path]) -> None:
    """Run one generator in a worker, then drop metadata and fix the final newline."""
    func, path = args
    func(path)
    _drop_svg_metadata(path)
    _normalise_text_output_file(path)


async def main() -> None:
    parser = argparse.ArgumentParser(
        description="Generate ELEC1100 circuit diagrams (SVG)"
    )
    parser.add_argument(
        "outdir",
        nargs="?",
        help="output directory for generated SVGs; defaults to this script's attachments folder",
    )
    args = parser.parse_args()

    if args.outdir:
        outdir = Path(args.outdir)
    else:
        outdir = Path(__file__).parent
    await outdir.mkdir(parents=True, exist_ok=True)

    outdir_path = Path(fspath(outdir))
    generators: list[tuple[Callable[[Path], None], Path]] = [
        (generate_series_resistor, outdir_path / "series.svg"),
        (generate_parallel_resistor, outdir_path / "parallel.svg"),
        (generate_kcl_node, outdir_path / "kcl.svg"),
        (generate_kvl_loop, outdir_path / "kvl.svg"),
        (generate_two_branch, outdir_path / "two_branch.svg"),
        (generate_bridge_two_sources, outdir_path / "bridge.svg"),
        (generate_symbol_resistor, outdir_path / "symbol_resistor.svg"),
        (generate_symbol_capacitor, outdir_path / "symbol_capacitor.svg"),
        (generate_symbol_diode, outdir_path / "symbol_diode.svg"),
        (generate_symbol_zener, outdir_path / "symbol_zener.svg"),
        (generate_symbol_voltage_source, outdir_path / "symbol_voltage_source.svg"),
        (generate_symbol_ground, outdir_path / "symbol_ground.svg"),
        (generate_symbol_npn, outdir_path / "symbol_npn.svg"),
        (generate_symbol_pnp, outdir_path / "symbol_pnp.svg"),
        (generate_equivalent_npn, outdir_path / "equivalent_npn.svg"),
        (generate_equivalent_pnp, outdir_path / "equivalent_pnp.svg"),
        (generate_series_diode_resistor, outdir_path / "series_diode_resistor.svg"),
        (generate_zener_clamp, outdir_path / "zener_clamp.svg"),
        (generate_npn_low_side_switch, outdir_path / "npn_low_side_switch.svg"),
        (generate_three_pin_regulator, outdir_path / "three_pin_regulator.svg"),
        (generate_h_bridge, outdir_path / "h_bridge.svg"),
        (generate_74hc14_pinout, outdir_path / "74hc14_pinout.svg"),
        (generate_l293_block, outdir_path / "l293_block.svg"),
    ]

    with Pool(processes=_MAX_POOL_WORKERS) as pool:
        pool.map(_run_generator, generators)


def __main__():
    """Run main on the uvloop backend."""
    runnify(main, backend_options={"use_uvloop": True})()


if __name__ == "__main__":
    __main__()
