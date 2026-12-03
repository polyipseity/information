#!/usr/bin/env python
# /// script
# dependencies = [
#   "matplotlib>=3.11.0",
# ]
# requires-python = ">=3.13.0"
# ///
"""Draw the diagrams the ELEC 3120 notes embed.

Each SVG is written beside this script so that the output can be committed.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib
from matplotlib.backends.backend_agg import FigureCanvasAgg
from matplotlib.figure import Figure
from matplotlib.patches import (
    Circle,
    Ellipse,
    FancyArrowPatch,
    FancyBboxPatch,
    Rectangle,
)

# matplotlib salts the element ids it generates with a fresh uuid4 per process,
# so this pin is what makes a re-run byte-identical to the committed SVG.
matplotlib.rcParams["svg.hashsalt"] = "information.academia-ingest"

MARK_COLOUR = "#37474f"
CURVE_COLOUR = "#8e24aa"
TEXT_COLOUR = "#37474f"
AGENT_FILL = "#d6e9d4"
EDGE_FILL = "#e6e6e6"

LOOP_SIZE = (9.2, 2.2)

ARQ_SIZE = (9.6, 5.4)
ARQ_SENDER_X = 1.60
ARQ_RECEIVER_X = 7.60
ARQ_TIME_X = 0.55
ARQ_TOP = 5.05
ARQ_BOTTOM = 0.35
ARQ_LOST_COLOUR = "#c62828"
BOX_CENTRE_Y = 1.20
BOX_HEIGHT = 0.46
BOX_ROUNDING = 0.08
LOOP_BOUNDARY = (2.70, 9.45, 0.44, 1.86)
RETURN_Y = 0.62
BYPASS_Y = 0.00

OCCUPANCY_TOP = 0.88
BITRATE_HIGH = 0.80
BITRATE_LOW = 0.16
LOWER_EDGE = 0.16
CUSHION_END = 0.60
FULL_EDGE = 0.94
BRACE_Y = -0.19

BBA_SIZE = (4.4, 3.4)


def _new_axes(figure: Figure):
    """Add one axis with its frame and ticks hidden."""
    axes = figure.add_subplot()
    axes.set_axis_off()
    return axes


def _double_arrow(axes, start: tuple[float, float], end: tuple[float, float]) -> None:
    """Draw a double-headed arrow between two points."""
    axes.add_patch(
        FancyArrowPatch(
            start,
            end,
            arrowstyle="<->",
            mutation_scale=11,
            color=MARK_COLOUR,
            linewidth=1.3,
            shrinkA=0,
            shrinkB=0,
        )
    )


def _span(
    axes,
    x_start: float,
    x_end: float,
    y: float,
    drop: float = 0.10,
) -> None:
    """Mark the width between two points with a double arrow and extensions."""
    _double_arrow(axes, (x_start, y), (x_end, y))
    for x in (x_start, x_end):
        axes.plot([x, x], [y + drop, y], color=MARK_COLOUR, linewidth=0.9)


def _extent_y(axes, y: float) -> None:
    """Mark a level on the vertical axis with a short horizontal tick."""
    axes.plot([-0.04, 0.04], [y, y], color=MARK_COLOUR, linewidth=1.1)


def _extent_x(axes, x: float) -> None:
    """Mark a position on the horizontal axis with a short vertical tick."""
    axes.plot([x, x], [-0.05, 0.05], color=MARK_COLOUR, linewidth=1.1)


def draw_axes_frame(axes) -> None:
    """Draw the L-shaped axis frame of the occupancy diagram."""
    axes.plot(
        [0.0, 1.06],
        [0.0, 0.0],
        color=MARK_COLOUR,
        linewidth=1.3,
    )
    axes.plot(
        [0.0, 0.0],
        [0.0, OCCUPANCY_TOP + 0.08],
        color=MARK_COLOUR,
        linewidth=1.3,
    )
    axes.add_patch(
        FancyArrowPatch(
            (1.0, 0.0),
            (1.06, 0.0),
            arrowstyle="-|>",
            mutation_scale=10,
            color=MARK_COLOUR,
            linewidth=1.3,
        )
    )
    axes.add_patch(
        FancyArrowPatch(
            (0.0, OCCUPANCY_TOP),
            (0.0, OCCUPANCY_TOP + 0.08),
            arrowstyle="-|>",
            mutation_scale=10,
            color=MARK_COLOUR,
            linewidth=1.3,
        )
    )


def draw_selection_rule(axes) -> None:
    """Draw the bitrate rule: a low plateau, a ramp, a high plateau."""
    vertices = [
        (0.0, BITRATE_LOW),
        (LOWER_EDGE, BITRATE_LOW),
        (CUSHION_END, BITRATE_HIGH),
        (FULL_EDGE, BITRATE_HIGH),
    ]
    axes.plot(
        [x for x, _ in vertices],
        [y for _, y in vertices],
        color=CURVE_COLOUR,
        linewidth=3.0,
        solid_capstyle="round",
    )
    for x, y in vertices:
        axes.add_patch(Circle((x, y), 0.022, facecolor=CURVE_COLOUR, edgecolor="none"))


def draw_bba_extents(axes) -> None:
    """Mark the two bitrate levels, the full buffer, and the three widths."""
    _extent_y(axes, BITRATE_LOW)
    _extent_y(axes, BITRATE_HIGH)
    _extent_x(axes, FULL_EDGE)
    _span(axes, 0.0, LOWER_EDGE, BRACE_Y)
    _span(axes, LOWER_EDGE, CUSHION_END, BRACE_Y)
    _span(axes, CUSHION_END, FULL_EDGE, BRACE_Y)


def build_bba0_selection() -> Figure:
    """Return the BBA-0 bitrate-selection drawing.

    It carries no text, because the note shows it as a card prompt, where a
    label would print the answer.
    """
    figure = Figure(figsize=BBA_SIZE, layout="tight")
    FigureCanvasAgg(figure)
    axes = _new_axes(figure)
    axes.set_xlim(-0.08, 1.14)
    axes.set_ylim(-0.34, OCCUPANCY_TOP + 0.12)
    axes.set_aspect("auto")
    draw_axes_frame(axes)
    draw_selection_rule(axes)
    draw_bba_extents(axes)
    return figure


def _box(
    axes,
    left: float,
    right: float,
    label: str,
    facecolor: str,
) -> None:
    """Draw a labelled rounded box centred on ``BOX_CENTRE_Y``."""
    half = BOX_HEIGHT / 2
    axes.add_patch(
        FancyBboxPatch(
            (left, BOX_CENTRE_Y - half),
            right - left,
            BOX_HEIGHT,
            boxstyle=f"round,pad=0,rounding_size={BOX_ROUNDING}",
            facecolor=facecolor,
            edgecolor=MARK_COLOUR,
            linewidth=1.2,
        )
    )
    axes.text(
        (left + right) / 2,
        BOX_CENTRE_Y,
        label,
        ha="center",
        va="center",
        fontsize=9,
        color=TEXT_COLOUR,
    )


def _poly_arrow(
    axes,
    points: tuple[tuple[float, float], ...],
    label: str,
    label_at: tuple[float, float],
    label_align: str = "center",
) -> None:
    """Draw a polyline carrying an arrowhead on its final segment."""
    for index, (start, end) in enumerate(zip(points, points[1:])):
        if index == len(points) - 2:
            axes.add_patch(
                FancyArrowPatch(
                    start,
                    end,
                    arrowstyle="-|>",
                    mutation_scale=11,
                    color=MARK_COLOUR,
                    linewidth=1.1,
                    shrinkA=0,
                    shrinkB=0,
                )
            )
        else:
            axes.plot(
                [start[0], end[0]], [start[1], end[1]], color=MARK_COLOUR, linewidth=1.1
            )
    axes.text(
        label_at[0],
        label_at[1],
        label,
        ha=label_align,
        va="bottom",
        fontsize=8.5,
        color=TEXT_COLOUR,
    )


def build_agent_execution_loop() -> Figure:
    """Return the agent execution loop drawing."""
    figure = Figure(figsize=LOOP_SIZE, layout="tight")
    FigureCanvasAgg(figure)
    axes = _new_axes(figure)
    axes.set_xlim(-0.25, 12.45)
    axes.set_ylim(-0.16, 2.05)
    axes.set_aspect("auto")

    left, right, bottom, top = LOOP_BOUNDARY
    axes.add_patch(
        FancyBboxPatch(
            (left, bottom),
            right - left,
            top - bottom,
            boxstyle="round,pad=0,rounding_size=0.10",
            facecolor="none",
            edgecolor=MARK_COLOUR,
            linewidth=1.1,
            linestyle=(0, (1.6, 1.6)),
        )
    )
    axes.text(
        (left + right) / 2,
        top - 0.10,
        "agent loop",
        ha="center",
        va="top",
        fontsize=8.5,
        color=TEXT_COLOUR,
    )

    _box(axes, 0.00, 2.00, "your prompt", EDGE_FILL)
    _box(axes, 3.05, 5.30, "the model\nevaluates", AGENT_FILL)
    _box(axes, 7.20, 9.20, "tool call(s)", AGENT_FILL)
    _box(axes, 10.30, 12.30, "final answer", EDGE_FILL)

    _poly_arrow(
        axes,
        ((2.00, BOX_CENTRE_Y), (3.05, BOX_CENTRE_Y)),
        "",
        (0.0, 0.0),
    )
    _poly_arrow(
        axes,
        ((5.30, BOX_CENTRE_Y), (7.20, BOX_CENTRE_Y)),
        "tool calls",
        (6.25, BOX_CENTRE_Y + 0.08),
    )
    _poly_arrow(
        axes,
        (
            (8.20, BOX_CENTRE_Y - BOX_HEIGHT / 2),
            (8.20, RETURN_Y),
            (4.18, RETURN_Y),
            (4.18, BOX_CENTRE_Y - BOX_HEIGHT / 2),
        ),
        "tool result",
        (6.20, RETURN_Y + 0.06),
    )
    _poly_arrow(
        axes,
        (
            (3.55, BOX_CENTRE_Y - BOX_HEIGHT / 2),
            (3.55, BYPASS_Y),
            (11.30, BYPASS_Y),
            (11.30, BOX_CENTRE_Y - BOX_HEIGHT / 2),
        ),
        "no tool calls",
        (7.40, BYPASS_Y + 0.04),
    )
    return figure


def _lifecycle(axes, x: float, label: str) -> None:
    """Draw one lifeline: a dashed vertical line under a name."""
    axes.plot(
        [x, x],
        [ARQ_BOTTOM, ARQ_TOP],
        color=MARK_COLOUR,
        linewidth=1.1,
        linestyle=(0, (4, 3)),
    )
    axes.text(
        x,
        ARQ_TOP + 0.06,
        label,
        ha="center",
        va="bottom",
        fontsize=9.5,
        color=TEXT_COLOUR,
    )


def _message_arrow(
    axes,
    y: float,
    start_x: float,
    end_x: float,
    label: str,
    colour: str = MARK_COLOUR,
) -> None:
    """Draw one labelled message between the two lifelines."""
    axes.add_patch(
        FancyArrowPatch(
            (start_x, y),
            (end_x, y),
            arrowstyle="-|>",
            mutation_scale=11,
            color=colour,
            linewidth=1.2,
            shrinkA=0,
            shrinkB=0,
        )
    )
    axes.text(
        (start_x + end_x) / 2,
        y + 0.07,
        label,
        ha="center",
        va="bottom",
        fontsize=8.5,
        color=colour if colour != MARK_COLOUR else TEXT_COLOUR,
    )


def _lost_cross(axes, x: float, y: float) -> None:
    """Mark a message that never arrives with a cross at its middle."""
    for sign in (1, -1):
        axes.plot(
            [x - 0.09, x + 0.09],
            [y - 0.09 * sign, y + 0.09 * sign],
            color=ARQ_LOST_COLOUR,
            linewidth=1.6,
        )


def _timer_marker(axes, y: float) -> None:
    """Mark the expiry of the sender's retransmission timer."""
    axes.add_patch(
        Circle(
            (ARQ_SENDER_X, y),
            0.13,
            facecolor="white",
            edgecolor=ARQ_LOST_COLOUR,
            linewidth=1.4,
        )
    )
    axes.plot(
        [ARQ_SENDER_X - 0.07, ARQ_SENDER_X + 0.07],
        [y, y],
        color=ARQ_LOST_COLOUR,
        linewidth=1.2,
    )
    axes.text(
        ARQ_SENDER_X - 0.22,
        y,
        "timer\nexpires",
        ha="right",
        va="center",
        fontsize=8,
        color=ARQ_LOST_COLOUR,
    )


def build_stop_and_wait() -> Figure:
    """Return the stop-and-wait time diagram."""
    figure = Figure(figsize=ARQ_SIZE, layout="tight")
    FigureCanvasAgg(figure)
    axes = _new_axes(figure)
    axes.set_xlim(0.0, 9.6)
    axes.set_ylim(0.0, 5.4)
    axes.set_aspect("auto")

    _lifecycle(axes, ARQ_SENDER_X, "Sender")
    _lifecycle(axes, ARQ_RECEIVER_X, "Receiver")

    axes.add_patch(
        FancyArrowPatch(
            (ARQ_TIME_X, ARQ_TOP),
            (ARQ_TIME_X, ARQ_BOTTOM),
            arrowstyle="-|>",
            mutation_scale=11,
            color=MARK_COLOUR,
            linewidth=1.1,
        )
    )
    axes.text(
        ARQ_TIME_X,
        ARQ_TOP + 0.06,
        "time",
        ha="center",
        va="bottom",
        fontsize=8.5,
        color=TEXT_COLOUR,
    )

    _message_arrow(axes, 4.60, ARQ_SENDER_X, ARQ_RECEIVER_X, "frame 0")
    _message_arrow(axes, 4.25, ARQ_RECEIVER_X, ARQ_SENDER_X, "ACK 0")

    _message_arrow(
        axes, 3.80, ARQ_SENDER_X, ARQ_RECEIVER_X, "frame 1 lost", colour=ARQ_LOST_COLOUR
    )
    _lost_cross(axes, (ARQ_SENDER_X + ARQ_RECEIVER_X) / 2, 3.80)
    _timer_marker(axes, 3.42)
    _message_arrow(axes, 3.05, ARQ_SENDER_X, ARQ_RECEIVER_X, "frame 1 sent again")
    _message_arrow(axes, 2.70, ARQ_RECEIVER_X, ARQ_SENDER_X, "ACK 1")

    _message_arrow(axes, 2.25, ARQ_SENDER_X, ARQ_RECEIVER_X, "frame 2")
    _message_arrow(
        axes, 1.90, ARQ_RECEIVER_X, ARQ_SENDER_X, "ACK 2 lost", colour=ARQ_LOST_COLOUR
    )
    _lost_cross(axes, (ARQ_SENDER_X + ARQ_RECEIVER_X) / 2, 1.90)
    _timer_marker(axes, 1.52)
    _message_arrow(axes, 1.15, ARQ_SENDER_X, ARQ_RECEIVER_X, "frame 2 sent again")
    axes.text(
        ARQ_RECEIVER_X + 0.12,
        1.15,
        "duplicate\ndiscarded",
        ha="left",
        va="center",
        fontsize=8,
        color=ARQ_LOST_COLOUR,
    )
    _message_arrow(axes, 0.70, ARQ_RECEIVER_X, ARQ_SENDER_X, "ACK 2 again")
    return figure


PIPE_LENGTH = 4.0
PIPE_DIAMETER = 1.2
MOUTH_HALF_WIDTH = 0.20
DIMENSION_GAP = 0.45

BODY_COLOUR = "#b39ddb"
MOUTH_COLOUR = "#6a1b9a"

PIPE_SIZE = (6.0, 1.9)


def _pipe_body(axes) -> None:
    """Draw the cylinder: a body, an ellipse at each end, and a dark mouth."""
    near_edge = MOUTH_HALF_WIDTH
    far_edge = MOUTH_HALF_WIDTH + PIPE_LENGTH
    axes.add_patch(
        Rectangle(
            (near_edge, -PIPE_DIAMETER / 2),
            PIPE_LENGTH,
            PIPE_DIAMETER,
            facecolor=BODY_COLOUR,
            edgecolor="none",
        )
    )
    for center in (near_edge, far_edge):
        axes.add_patch(
            Ellipse(
                (center, 0.0),
                2 * MOUTH_HALF_WIDTH,
                PIPE_DIAMETER,
                facecolor=BODY_COLOUR,
                edgecolor="none",
            )
        )
    axes.add_patch(
        Ellipse(
            (near_edge, 0.0),
            2 * MOUTH_HALF_WIDTH,
            PIPE_DIAMETER,
            facecolor=MOUTH_COLOUR,
            edgecolor="none",
        )
    )


def _pipe_extent(
    axes,
    start: tuple[float, float],
    end: tuple[float, float],
    *extensions: tuple[tuple[float, float], tuple[float, float]],
) -> None:
    """Mark one extent of the pipe with a double arrow and extension lines."""
    axes.add_patch(
        FancyArrowPatch(
            start,
            end,
            arrowstyle="<->",
            mutation_scale=9,
            color=MARK_COLOUR,
            linewidth=1.2,
            shrinkA=0,
            shrinkB=0,
        )
    )
    for extension_start, extension_end in extensions:
        axes.plot(
            [extension_start[0], extension_end[0]],
            [extension_start[1], extension_end[1]],
            color=MARK_COLOUR,
            linewidth=0.7,
        )


def _pipe_extents(axes) -> None:
    """Mark the pipe's width at the mouth and its length along the body."""
    width_x = -DIMENSION_GAP / 2
    axes.add_patch(
        FancyArrowPatch(
            (width_x, -PIPE_DIAMETER / 2),
            (width_x, PIPE_DIAMETER / 2),
            arrowstyle="<->",
            mutation_scale=9,
            color=MARK_COLOUR,
            linewidth=1.2,
            shrinkA=0,
            shrinkB=0,
        )
    )
    for y in (-PIPE_DIAMETER / 2, PIPE_DIAMETER / 2):
        axes.plot([width_x, MOUTH_HALF_WIDTH], [y, y], color=MARK_COLOUR, linewidth=0.7)

    body_start = MOUTH_HALF_WIDTH
    body_end = MOUTH_HALF_WIDTH + PIPE_LENGTH
    length_y = -(PIPE_DIAMETER / 2 + DIMENSION_GAP)
    axes.add_patch(
        FancyArrowPatch(
            (body_start, length_y),
            (body_end, length_y),
            arrowstyle="<->",
            mutation_scale=9,
            color=MARK_COLOUR,
            linewidth=1.2,
            shrinkA=0,
            shrinkB=0,
        )
    )
    for x in (body_start, body_end):
        axes.plot(
            [x, x],
            [-PIPE_DIAMETER / 2, length_y],
            color=MARK_COLOUR,
            linewidth=0.7,
        )


def build_pipe_model() -> Figure:
    """Return the pipe-model drawing."""
    figure = Figure(figsize=PIPE_SIZE, layout="tight")
    FigureCanvasAgg(figure)
    axes = figure.add_subplot()
    axes.set_axis_off()
    axes.set_aspect("equal")
    _pipe_body(axes)
    _pipe_extents(axes)
    return figure


FIGURES = (
    ("bba0_bitrate_selection.svg", build_bba0_selection),
    ("agent_execution_loop.svg", build_agent_execution_loop),
    ("stop_and_wait.svg", build_stop_and_wait),
    ("link_pipe_model.svg", build_pipe_model),
)


def _normalise_text_output(svg: str) -> str:
    """Strip trailing spaces and tabs from every line, then end the file in one newline.

    The repository's hooks fix both at commit time, so a drawing that kept either
    would show up modified the moment it was committed.
    """
    lines = [line.rstrip(" \t\r") for line in svg.split("\n")]
    while lines and not lines[-1]:
        lines.pop()
    return "\n".join(lines) + "\n"


def _drop_svg_metadata(path: Path) -> None:
    """Remove the RDF block that carries the library version.

    matplotlib writes ``Matplotlib vX.Y.Z`` into ``<dc:title>``, so an upgrade
    rewrites every drawing, touched or not.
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


def _write_svg(path: Path) -> None:
    """Correct the trailing newline and the version stamp of a written SVG.

    ``savefig`` writes the bytes itself, so both get fixed after the write.
    """
    _drop_svg_metadata(path)
    text = path.read_text(encoding="utf-8")
    path.write_text(_normalise_text_output(text), encoding="utf-8")


def main(argv: list[str] | None = None) -> None:
    """Write each drawing in ``FIGURES`` beside this script."""
    del argv
    for name, build in FIGURES:
        output = Path(__file__).with_name(name)
        build().savefig(output, format="svg", transparent=True, metadata={"Date": None})
        _write_svg(output)
        print(output)


def __main__() -> None:
    """Run the generator."""
    main()


if __name__ == "__main__":
    __main__()
